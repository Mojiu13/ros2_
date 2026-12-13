# F-KINEMATICS｜机器人运动学

> FOUNDATION · 独立选修 · 非求职门禁

## 目标
机器人运动学：形成可解释、可计算或可实验验证的能力，而非记忆工具接口。

## 建议前置
MODEL-01 经验有帮助；F-MATH 中线性代数可按需补。按实际缺口补齐；不阻塞 CORE。

## 可独立学习的小节
- SO(3)/SE(3)、旋转矩阵/四元数、齐次变换
- FK、IK、DH/POE
- Jacobian、速度与奇异性、冗余

## 实践
用 2R/3R 模型手算 FK/IK，再用数值工具与 TF/MoveIt 对照；比较 Jacobian 数值差分与解析结果，观察奇异性。AI 可生成代码与辅助推导，学习者必须解释假设、预测、核对结果与局限。每次只选择一个小节或可验证目标。

## 自测与完成标准
能在不同 frame 间计算 pose，分析 IK 多解/不可达及奇异性，独立验证简单模型。允许阶段性暂停；已验证小节保留证据，整个模块完成才标 Completed。不要求正式 CORE 面试。

## 与主线/其他模块的关系
MODEL-01、MOVEIT-01、DLC-ROBOT-MATH。后续可选：F-DYNAMICS、F-PLANNING。均非强制。

## 恢复
新对话读取本模块、对应索引、教学提示词、已存在的选修记录；若有关联 CORE/DLC 实践则读其真实报告。完成小节时可在 docs/foundation/F-KINEMATICS/NOTES.md 记录目标、理解、实验、证据、下一小节；更新 LEARNING_STATUS.md 的独立选修区，不改变 CORE/Gate。
