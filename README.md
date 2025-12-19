- MACE (Message passing Atomic Cluster Expansion) is a machine learning force field framework designed to accurately predict atomic energies and forces.
- It efficiently captures many-body interactions using cluster expansions, enabling fast and precise simulations of materials.
- By implementing MACE, computational time can be reduced significantly while maintaining high accuracy for energy and force predictions.


Results:



```markdown

**Results: TRAIN and VALID**
 _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ __ _ _ _ _ _ _ _ _ _ __ _ _ _ _ _ _
| config_type   | RMSE E / meV / atom | RMSE F / meV / A | relative F RMSE % |
|---------------|---------------------|------------------|-------------------|
| train_Default |         0.1         |       7.9        |      0.61         |
| valid_Default |         0.1         |       8.3        |      0.65         |
| _ _ _ _ _ _ _ _ _ __ _ _ _ _ _ _ _ _| _ __ _ _ _ _ _ _ |_ _ _ __ _ _ _ _ _ |

**Results: TEST**
 _ _ _ _ _ _ _ _ _ __ _ _ _ _ _ _ _ _ _ __ _ _ _ _ _ _ _ _ _ __ _ _ _ _ _ _ _ 
| config_type   | RMSE E / meV / atom | RMSE F / meV / A | relative F RMSE % |
|---------------|---------------------|------------------|-------------------|
| test_Default  |        0.1          |        8.4       |       0.67        |
| _ _ _ _ _ _ _ |_ _ __ _ _ _ _ _ _ _ |_ _ _ _ _ _ _ _ _ |_ _ _ _ _ __ _  _ _|
