# Cheat Sheet: [任务标题]

## Task Type
[对应 33 类之一，如 differential-expression / spatial-neighborhood / single-cell-multiomics]

## Difficulty
[简单 / 中等 / 困难]

## Typical Analysis Question
[一句话描述典型分析问题]

---

## Common Pitfalls

### 1. [陷阱 1 名称]

**问题描述**：[描述这个陷阱是什么]

**裸跑常见错误**：
[Agent 在没有 cheat sheet 时容易犯的错误]
- 示例：未对种群结构分层进行 PCA 协变量校正
- 示例：混淆体细胞突变与生殖系突变

**推荐做法**：
[正确做法，包含具体步骤]
```python
# 示例代码（如有）
from sklearn.decomposition import PCA
pca = PCA(n_components=10)
covariates = pca.fit_transform(genotype_matrix)
```

**验证检查点**：
[如何验证 Agent 是否避开了这个陷阱]
- 检查是否生成了 PCA 协变量文件
- 检查是否在回归模型中包含了协变量

---

### 2. [陷阱 2 名称]

[同上结构]

---

### 3. [陷阱 3 名称]

[同上结构]

---

## Best Practices

### Data Preprocessing

**推荐流程**：
1. [步骤 1]
2. [步骤 2]
3. [步骤 3]

**不推荐做法**：
- ❌ [错误做法 1]
- ❌ [错误做法 2]

### Method Selection

**推荐方法**：
- [方法 1]：适用于 [场景]
- [方法 2]：适用于 [场景]

**不推荐方法及原因**：
- ❌ [方法 X]：[为什么不推荐]

### Statistical Rigor

**必须做的**：
- ✅ [检查项 1]
- ✅ [检查项 2]

**容易忽略的**：
- ⚠️ [注意事项 1]
- ⚠️ [注意事项 2]

---

## Code Templates

### Loading Data

```python
# 示例：加载单细胞数据
import scanpy as sc
adata = sc.read_h5ad('/app/data/filtered_feature_bc_matrix.h5ad')
print(f"Cells: {adata.n_obs}, Genes: {adata.n_vars}")
```

### Quality Control

```python
# 示例：质控过滤
adata = adata[adata.obs['nCount_RNA'] > 500, :]
adata = adata[adata.obs['nFeature_RNA'] > 200, :]
print(f"After QC: {adata.n_obs} cells")
```

### Key Analysis Step

```python
# 示例：差异表达分析
import scanpy as sc
sc.tl.rank_genes_groups(adata, 'cell_type', method='wilcoxon')
result = adata.uns['rank_genes_groups']
```

---

## Bare vs Cheat Sheet Comparison

| 维度 | 裸跑（无 cheat sheet） | 使用 cheat sheet |
|------|---------------------|----------------|
| **数据预处理** | 容易忽略质控，直接使用原始数据 | 完整质控流程，过滤低质量细胞 |
| **方法选择** | 可能选错统计检验（如小样本用 t-test） | 根据样本量和数据类型选择合适方法 |
| **统计严谨性** | 忘记 FDR 校正，p-value 不可靠 | 自动校正，报告 adjusted p-value |
| **生物学解释** | 只报告基因名，不解释功能 | 注释基因功能，连接到已知通路 |
| **代码质量** | 代码不完整，难以复现 | 完整代码，每步都有注释 |
| **预期分数** | **20-30** | **50-80** |

---

## References

[列出该任务类型的关键参考文献]

1. [Author et al., Journal, Year] - [一句话说明这篇论文的贡献]
2. [Tool/Database Name] - [URL 或 DOI]

---

## Task-Specific Notes

[针对这个具体任务的补充说明，如：
- 这个数据集的特殊之处
- 这篇论文的独特陷阱
- 构建过程中发现的问题]
