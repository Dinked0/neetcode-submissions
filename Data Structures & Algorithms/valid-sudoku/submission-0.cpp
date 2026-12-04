class Solution {
public:
    bool isValidSudoku(vector<vector<char>>& board) {
        for(int i = 0; i < board[0].size(); i++){
            unordered_map<char, int> seen;
            for(int j = 0; j < board[0].size(); j++){
                if(board[i][j] != '.'){
                    if(seen[board[i][j]] == 0)
                        seen[board[i][j]]++;
                    else
                        return false;
                }
            }
            seen.clear();
            int k = 0;
            while(k < board[0].size()){
                if(board[k][i] != '.'){
                    if(seen[board[k][i]] == 0)
                        seen[board[k][i]]++;
                    else 
                        return false;
                }
                k++;
            } 
        }
        unordered_map<char, int> seen;
        int k = 0;
        int cnt = 0;
        while(true){
            for(int i = 0; i < 3; i++){
                for(int j = 0; j < 3; j++){
                    if(board[i+cnt][k+j] != '.'){
                        if(seen[board[i+cnt][k+j]] == 0)
                            seen[board[i+cnt][k+j]]++;
                        else
                            return false;
                    }
                }
            }

            seen.clear();
            k += 3;

            if(k == 9){
                k = 0;
                cnt += 3;
            }

            if(cnt == 9) break;
        }
        return true;
    }
};
