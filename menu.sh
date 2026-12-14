#!/usr/bin/env bash

BASE_URL="https://raw.githubusercontent.com/harsh080705/LP-3/main"

has_tty() {
    { : </dev/tty && : >/dev/tty; } 2>/dev/null
}

read_input() {
    local prompt="$1"
    local __var="$2"
    local __val=""
    if has_tty; then
        printf "%s" "$prompt" >/dev/tty
        if ! IFS= read -r __val </dev/tty; then
            exit 0
        fi
    else
        printf "%s" "$prompt"
        if ! IFS= read -r __val; then
            exit 0
        fi
    fi
    printf -v "$__var" '%s' "$__val"
}

show_and_maybe_run() {
    local file="$1"
    local hint="$2"
    local cmd=""

    echo ""
    echo "Fetching $file..."
    if ! curl -fsSL "$BASE_URL/$file" -o "$file"; then
        echo "Error: failed to download $BASE_URL/$file"
        return 1
    fi

    echo ""
    echo "================ CODE START: $file ================"
    cat "$file"
    echo ""
    echo "================ CODE END: $file =================="
    echo ""
    echo "Saved locally : ./$file"

    case "$file" in
        *.py)
            if [ -x ".venv/bin/python3" ]; then
                cmd=".venv/bin/python3 $file"
            else
                cmd="python3 $file"
            fi
            ;;
        *.sol)
            cmd="Open https://remix.ethereum.org and paste $file (Solidity ^0.8.0)"
            ;;
        *.md)
            cmd="cat $file"
            ;;
    esac

    echo "Execute cmd   : $cmd"
    if [ -n "$hint" ]; then
        echo "Notes/Input   : $hint"
    fi
    echo ""

    if [[ "$file" == *.py ]]; then
        local action=""
        read_input "Action — [y] Run now, [b] Back to menu, [q] Quit [q]: " action
        case "$action" in
            y|Y)
                if [[ "$file" == 05_ml_* || "$file" == 06_ml_* || "$file" == 07_ml_* || "$file" == 08_ml_* ]]; then
                    local pybin="python3"
                    [ -x ".venv/bin/python3" ] && pybin=".venv/bin/python3"
                    if ! "$pybin" -c "import numpy, pandas, matplotlib, sklearn" 2>/dev/null; then
                        local inst=""
                        read_input "Missing ML packages (numpy/pandas/matplotlib/sklearn). Install via setup_ubuntu.sh now? [Y/n]: " inst
                        if [[ ! "$inst" =~ ^[nN]$ ]]; then
                            curl -fsSL "$BASE_URL/setup_ubuntu.sh" -o setup_ubuntu.sh
                            bash setup_ubuntu.sh
                            [ -x ".venv/bin/python3" ] && cmd=".venv/bin/python3 $file"
                        fi
                    fi
                fi
                echo ""
                if has_tty; then
                    $cmd </dev/tty
                else
                    $cmd
                fi
                echo ""
                read_input "Press Enter to return to menu (or q to quit): " action
                [[ "$action" == "q" || "$action" == "Q" ]] && exit 0
                ;;
            b|B)
                return 0
                ;;
            *)
                exit 0
                ;;
        esac
    else
        local action=""
        read_input "Action — [b] Back to menu, [q] Quit [q]: " action
        case "$action" in
            b|B) return 0 ;;
            *) exit 0 ;;
        esac
    fi
}

menu_daa() {
    while true; do
        echo ""
        echo "--- DAA Programs ---"
        echo "  1) Fibonacci (Iterative & Recursive)   [01_daa_fibonacci.py]"
        echo "  2) Huffman Encoding (Greedy)           [02_daa_huffman.py]"
        echo "  3) Fractional Knapsack (Greedy)        [03_daa_fractional_knapsack.py]"
        echo "  4) 8 Queens with First Queen Placed    [04_daa_n_queens.py]"
        echo "  0) Back"
        local c=""
        read_input "Select DAA program (0-4): " c
        case "$c" in
            1) show_and_maybe_run "01_daa_fibonacci.py" "Sample input: 6" ;;
            2) show_and_maybe_run "02_daa_huffman.py" "Sample input: chars='a b c d e f', freqs='5 9 12 13 16 45'" ;;
            3) show_and_maybe_run "03_daa_fractional_knapsack.py" "Sample input: n=3, items=(60 10), (100 20), (120 30), capacity=50" ;;
            4) show_and_maybe_run "04_daa_n_queens.py" "Sample input: row=0, col=0" ;;
            0) return 0 ;;
            *) echo "Invalid option. Try again." ;;
        esac
    done
}

menu_ml() {
    while true; do
        echo ""
        echo "--- ML Programs ---"
        echo "  1) Uber Fare Prediction                [05_ml_uber_fare.py]"
        echo "  2) KNN on diabetes.csv                 [06_ml_knn_diabetes.py]"
        echo "  3) K-Means Clustering on sales data    [07_ml_kmeans_sales.py]"
        echo "  4) Gradient Descent y = (x + 3)^2      [08_ml_gradient_descent.py]"
        echo "  0) Back"
        local c=""
        read_input "Select ML program (0-4): " c
        case "$c" in
            1) show_and_maybe_run "05_ml_uber_fare.py" "Needs uber.csv (auto-searches or pass path as arg)" ;;
            2) show_and_maybe_run "06_ml_knn_diabetes.py" "Needs diabetes.csv (auto-searches or pass path as arg)" ;;
            3) show_and_maybe_run "07_ml_kmeans_sales.py" "Needs sales_data_sample.csv; then enter K (e.g. 3 or 4)" ;;
            4) show_and_maybe_run "08_ml_gradient_descent.py" "No dataset needed; finds min near x=-3" ;;
            0) return 0 ;;
            *) echo "Invalid option. Try again." ;;
        esac
    done
}

menu_bt() {
    while true; do
        echo ""
        echo "--- BT (Blockchain Technology) ---"
        echo "  1) Student Data Smart Contract         [09_bt_student_data.sol]"
        echo "  2) MetaMask Notes & Survey Report      [10_bt_notes_and_survey.md]"
        echo "  0) Back"
        local c=""
        read_input "Select BT item (0-2): " c
        case "$c" in
            1) show_and_maybe_run "09_bt_student_data.sol" "Paste into remix.ethereum.org, compile 0.8.x, deploy & test fallback 0x1234" ;;
            2) show_and_maybe_run "10_bt_notes_and_survey.md" "Reference notes for BT 1, BT 2, and BT 4" ;;
            0) return 0 ;;
            *) echo "Invalid option. Try again." ;;
        esac
    done
}

menu_all() {
    while true; do
        echo ""
        echo "--- All Practicals (Sequential) ---"
        echo "  1) DAA 1 - Fibonacci                   [01_daa_fibonacci.py]"
        echo "  2) DAA 2 - Huffman Encoding            [02_daa_huffman.py]"
        echo "  3) DAA 3 - Fractional Knapsack         [03_daa_fractional_knapsack.py]"
        echo "  4) DAA 4 - 8 Queens                    [04_daa_n_queens.py]"
        echo "  5) ML  1 - Uber Fare Prediction        [05_ml_uber_fare.py]"
        echo "  6) ML  2 - KNN Diabetes                [06_ml_knn_diabetes.py]"
        echo "  7) ML  3 - K-Means Sales               [07_ml_kmeans_sales.py]"
        echo "  8) ML  4 - Gradient Descent            [08_ml_gradient_descent.py]"
        echo "  9) BT  3 - StudentData Solidity        [09_bt_student_data.sol]"
        echo " 10) BT  1/2/4 - Notes & Survey          [10_bt_notes_and_survey.md]"
        echo "  0) Back"
        local c=""
        read_input "Select item (0-10): " c
        case "$c" in
            1) show_and_maybe_run "01_daa_fibonacci.py" "Sample input: 6" ;;
            2) show_and_maybe_run "02_daa_huffman.py" "Sample input: chars='a b c d e f', freqs='5 9 12 13 16 45'" ;;
            3) show_and_maybe_run "03_daa_fractional_knapsack.py" "Sample input: n=3, items=(60 10), (100 20), (120 30), capacity=50" ;;
            4) show_and_maybe_run "04_daa_n_queens.py" "Sample input: row=0, col=0" ;;
            5) show_and_maybe_run "05_ml_uber_fare.py" "Needs uber.csv (auto-searches or pass path as arg)" ;;
            6) show_and_maybe_run "06_ml_knn_diabetes.py" "Needs diabetes.csv (auto-searches or pass path as arg)" ;;
            7) show_and_maybe_run "07_ml_kmeans_sales.py" "Needs sales_data_sample.csv; then enter K (e.g. 3 or 4)" ;;
            8) show_and_maybe_run "08_ml_gradient_descent.py" "No dataset needed; finds min near x=-3" ;;
            9) show_and_maybe_run "09_bt_student_data.sol" "Paste into remix.ethereum.org, compile 0.8.x, deploy & test fallback 0x1234" ;;
            10) show_and_maybe_run "10_bt_notes_and_survey.md" "Reference notes for BT 1, BT 2, and BT 4" ;;
            0) return 0 ;;
            *) echo "Invalid option. Try again." ;;
        esac
    done
}

main() {
    while true; do
        echo ""
        echo "========================================"
        echo "     LP-3 Practical Exam Launcher       "
        echo "========================================"
        echo "  1) DAA (Algorithms)"
        echo "  2) ML  (Machine Learning)"
        echo "  3) BT  (Blockchain Technology)"
        echo "  4) All Programs (01 - 10)"
        echo "  0) Exit"
        local cat_choice=""
        read_input "Choose category (0-4): " cat_choice
        case "$cat_choice" in
            1) menu_daa ;;
            2) menu_ml ;;
            3) menu_bt ;;
            4) menu_all ;;
            0) echo "Bye!"; exit 0 ;;
            *) echo "Invalid option. Enter 0-4." ;;
        esac
    done
}

main "$@"
