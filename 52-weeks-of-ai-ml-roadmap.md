# 52 Weeks of AI/ML - Hands-On Project Roadmap

This roadmap outlines one practical project per week for a full year. For each week you get: the model to build, libraries/frameworks, where to get the dataset, the primary algorithm, and whether it is Supervised or Unsupervised.

Tip: Keep a consistent workflow each week - EDA -> Baseline -> Feature Engineering -> Model -> Evaluation -> Report. Track experiments with MLflow or Weights & Biases, and keep your repo organized: data/, notebooks/, src/, models/, reports/.

---

## Week 1 - Tabular: House Price Prediction
- Model: Predict home prices (regression)
- Libraries/Frameworks: pandas, scikit-learn, numpy, matplotlib, seaborn
- Dataset: Kaggle - House Prices: Advanced Regression Techniques
- Algorithm: Linear Regression (OLS) + Regularization (Ridge/Lasso)
- Type: Supervised

## Week 2 - Tabular: Titanic Survival
- Model: Binary classification for survival
- Libraries/Frameworks: pandas, scikit-learn
- Dataset: Kaggle - Titanic: Machine Learning from Disaster
- Algorithm: Logistic Regression
- Type: Supervised

## Week 3 - Tabular: Customer Churn
- Model: Predict churn for telecom
- Libraries/Frameworks: scikit-learn, xgboost
- Dataset: IBM Telco Customer Churn (Kaggle)
- Algorithm: Gradient Boosting (XGBoost)
- Type: Supervised

## Week 4 - Tabular: Credit Risk Scoring
- Model: Default prediction
- Libraries/Frameworks: scikit-learn, lightgbm
- Dataset: UCI - Statlog (German Credit Data)
- Algorithm: LightGBM
- Type: Supervised

## Week 5 - Tabular: Income Classification
- Model: Predict >50K income
- Libraries/Frameworks: scikit-learn
- Dataset: UCI - Adult
- Algorithm: Decision Tree + Random Forest
- Type: Supervised

## Week 6 - Tabular: Marketing Campaign Response
- Model: Predict response to marketing
- Libraries/Frameworks: scikit-learn, catboost
- Dataset: UCI - Bank Marketing
- Algorithm: CatBoost
- Type: Supervised

## Week 7 - Tabular: Fraud Detection (Imbalanced)
- Model: Credit card fraud detection
- Libraries/Frameworks: scikit-learn, imbalanced-learn, xgboost
- Dataset: Kaggle - Credit Card Fraud Detection
- Algorithm: XGBoost + SMOTE/undersampling
- Type: Supervised

## Week 8 - Time Series: Electricity Demand Forecasting
- Model: Forecast future electricity demand
- Libraries/Frameworks: pandas, statsmodels, prophet (or neuralprophet)
- Dataset: UCI or Kaggle - Household Power Consumption
- Algorithm: Prophet (additive time series)
- Type: Supervised

## Week 9 - Time Series: Retail Sales Forecasting
- Model: Store-item sales forecasting
- Libraries/Frameworks: xgboost, lightgbm
- Dataset: Kaggle - Store Item Demand Forecasting Challenge
- Algorithm: Gradient Boosting on lag features
- Type: Supervised

## Week 10 - Time Series: ARIMA Baseline
- Model: Univariate time series forecasting
- Libraries/Frameworks: statsmodels
- Dataset: AirPassengers (built-in) or airline passengers (Kaggle)
- Algorithm: ARIMA/SARIMA
- Type: Supervised

## Week 11 - Computer Vision: Digit Recognition (MNIST)
- Model: Handwritten digit classifier
- Libraries/Frameworks: PyTorch (torch, torchvision) or TensorFlow/Keras
- Dataset: MNIST (torchvision.datasets or Kaggle)
- Algorithm: CNN (LeNet-like)
- Type: Supervised

## Week 12 - Computer Vision: CIFAR-10 Image Classification
- Model: 10-class image classifier
- Libraries/Frameworks: PyTorch or TensorFlow/Keras
- Dataset: CIFAR-10 (torchvision.datasets)
- Algorithm: CNN (ResNet18) - transfer learning
- Type: Supervised

## Week 13 - Computer Vision: Flower Species Classification
- Model: Oxford 102 Flowers (or Kaggle Flowers)
- Libraries/Frameworks: PyTorch, torchvision, albumentations
- Dataset: Oxford Flowers 102 (University of Oxford) or Kaggle
- Algorithm: Transfer learning (EfficientNet or MobileNetV2)
- Type: Supervised

## Week 14 - Computer Vision: Cats vs Dogs
- Model: Binary image classifier
- Libraries/Frameworks: TensorFlow/Keras
- Dataset: Kaggle - Dogs vs. Cats
- Algorithm: CNN + data augmentation
- Type: Supervised

## Week 15 - Computer Vision: Pneumonia Detection (Medical)
- Model: Chest X-ray classification
- Libraries/Frameworks: PyTorch/TensorFlow, torchvision, albumentations
- Dataset: Kaggle - Chest X-Ray Images (Pneumonia)
- Algorithm: Transfer learning (DenseNet121)
- Type: Supervised

## Week 16 - Computer Vision: Fashion-MNIST
- Model: Apparel image classifier
- Libraries/Frameworks: TensorFlow/Keras or PyTorch
- Dataset: Fashion-MNIST (Zalando)
- Algorithm: CNN baseline
- Type: Supervised

## Week 17 - NLP: Sentiment Analysis (IMDB)
- Model: Movie review sentiment classification
- Libraries/Frameworks: TensorFlow/Keras or PyTorch
- Dataset: IMDB (Keras datasets or Hugging Face Datasets)
- Algorithm: BiLSTM/GRU or 1D CNN
- Type: Supervised

## Week 18 - NLP: Toxic Comment Classification
- Model: Multi-label toxicity classification
- Libraries/Frameworks: transformers (Hugging Face), PyTorch
- Dataset: Kaggle - Toxic Comment Classification Challenge
- Algorithm: Fine-tune DistilBERT/BERT
- Type: Supervised

## Week 19 - NLP: News Topic Classification
- Model: News topic/category prediction
- Libraries/Frameworks: scikit-learn
- Dataset: 20 Newsgroups (sklearn.datasets)
- Algorithm: TF-IDF + Linear SVM/Logistic Regression
- Type: Supervised

## Week 20 - NLP: SMS Spam Detection
- Model: Spam/ham classifier
- Libraries/Frameworks: scikit-learn
- Dataset: UCI - SMS Spam Collection
- Algorithm: Naive Bayes (Multinomial)
- Type: Supervised

## Week 21 - NLP: Named Entity Recognition
- Model: Token-level NER
- Libraries/Frameworks: transformers (Hugging Face), seqeval
- Dataset: CoNLL-2003 (Hugging Face Datasets)
- Algorithm: Fine-tune BERT for token classification
- Type: Supervised

## Week 22 - NLP: Question Answering (Extractive)
- Model: SQuAD-style QA
- Libraries/Frameworks: transformers
- Dataset: SQuAD v1.1/v2.0 (Hugging Face Datasets)
- Algorithm: Fine-tune DistilBERT/BERT QA head
- Type: Supervised

## Week 23 - NLP: Paraphrase Identification
- Model: Determine if two sentences are paraphrases
- Libraries/Frameworks: transformers
- Dataset: Quora Question Pairs (Kaggle/HF)
- Algorithm: Fine-tune RoBERTa/DeBERTa for classification
- Type: Supervised

## Week 24 - NLP: Topic Modeling (Unlabeled)
- Model: Discover latent topics in documents
- Libraries/Frameworks: gensim, scikit-learn
- Dataset: BBC News or any unlabeled news dump (Hugging Face)
- Algorithm: LDA (Latent Dirichlet Allocation)
- Type: Unsupervised

## Week 25 - NLP: Document Clustering
- Model: Cluster documents by content
- Libraries/Frameworks: scikit-learn, sentence-transformers
- Dataset: 20 Newsgroups (no labels used)
- Algorithm: Embeddings + K-Means
- Type: Unsupervised

## Week 26 - NLP: Word Embeddings
- Model: Learn word vectors
- Libraries/Frameworks: gensim
- Dataset: Wikipedia dump or large text corpora (Hugging Face)
- Algorithm: Word2Vec (skip-gram/CBOW)
- Type: Unsupervised

## Week 27 - Recommender Systems: Movie Ratings Prediction
- Model: Predict user ratings
- Libraries/Frameworks: surprise (scikit-surprise), pandas
- Dataset: MovieLens 100K/1M
- Algorithm: Matrix Factorization (SVD)
- Type: Supervised

## Week 28 - Recommender Systems: Implicit Feedback
- Model: Top-N recommendations from implicit signals
- Libraries/Frameworks: implicit (ALS), scipy
- Dataset: MovieLens implicit (play counts) or Last.fm
- Algorithm: ALS (implicit matrix factorization)
- Type: Unsupervised (self-supervised/implicit)

## Week 29 - Anomaly Detection: Isolation Forest
- Model: Detect anomalies in transactions
- Libraries/Frameworks: scikit-learn
- Dataset: Credit card transactions (use only features)
- Algorithm: Isolation Forest
- Type: Unsupervised

## Week 30 - Anomaly Detection: Autoencoder
- Model: Reconstruct normal patterns
- Libraries/Frameworks: TensorFlow/Keras or PyTorch
- Dataset: KDD Cup 1999 (preprocessed), or normal-only subset
- Algorithm: Dense/Convolutional Autoencoder
- Type: Unsupervised

## Week 31 - Clustering: K-Means on Tabular
- Model: Customer segmentation
- Libraries/Frameworks: scikit-learn
- Dataset: Mall Customers (Kaggle)
- Algorithm: K-Means + silhouette score
- Type: Unsupervised

## Week 32 - Clustering: DBSCAN
- Model: Discover arbitrarily shaped clusters
- Libraries/Frameworks: scikit-learn
- Dataset: make_moons/make_blobs or real spatial data
- Algorithm: DBSCAN
- Type: Unsupervised

## Week 33 - Clustering: Gaussian Mixture Models
- Model: Soft clustering
- Libraries/Frameworks: scikit-learn
- Dataset: Wine Quality (no labels used)
- Algorithm: GMM (EM algorithm)
- Type: Unsupervised

## Week 34 - Dimensionality Reduction: PCA
- Model: Reduce dimensionality and visualize
- Libraries/Frameworks: scikit-learn, matplotlib
- Dataset: MNIST (flattened) or other high-dimensional data
- Algorithm: PCA
- Type: Unsupervised

## Week 35 - Dimensionality Reduction: t-SNE/UMAP
- Model: 2D visualization of embeddings
- Libraries/Frameworks: openTSNE or umap-learn
- Dataset: CIFAR-10 features or sentence embeddings
- Algorithm: t-SNE or UMAP
- Type: Unsupervised

## Week 36 - Outlier Detection: One-Class SVM
- Model: Novelty detection
- Libraries/Frameworks: scikit-learn
- Dataset: Synthetic or real sensor data
- Algorithm: One-Class SVM (RBF kernel)
- Type: Unsupervised

## Week 37 - NLP: Text Summarization (Abstractive, Small)
- Model: Headline generation or short summarization
- Libraries/Frameworks: transformers
- Dataset: CNN/DailyMail (subset) or XSum
- Algorithm: Fine-tune T5-small or BART
- Type: Supervised

## Week 38 - NLP: Machine Translation (Tiny)
- Model: English <-> German (small subset)
- Libraries/Frameworks: transformers
- Dataset: WMT (subset via Hugging Face Datasets)
- Algorithm: Fine-tune MarianMT
- Type: Supervised

## Week 39 - Computer Vision: Image Segmentation
- Model: Semantic segmentation (roads/people/objects)
- Libraries/Frameworks: PyTorch, segmentation-models-pytorch
- Dataset: Cityscapes (small subset) or Pascal VOC
- Algorithm: U-Net or DeepLabv3
- Type: Supervised

## Week 40 - Computer Vision: Object Detection
- Model: Detect objects in images
- Libraries/Frameworks: Ultralytics YOLOv5/YOLOv8 or Detectron2
- Dataset: COCO (subset) or Pascal VOC
- Algorithm: YOLOv5/YOLOv8
- Type: Supervised

## Week 41 - Computer Vision: Few-Shot Transfer Learning
- Model: Classify with limited labels
- Libraries/Frameworks: PyTorch, timm
- Dataset: Caltech-101 (subset)
- Algorithm: Frozen backbone + linear probe
- Type: Supervised

## Week 42 - Tabular: Stacking/Ensembling
- Model: Blend multiple models for uplift
- Libraries/Frameworks: scikit-learn, xgboost, lightgbm
- Dataset: Titanic/Adult/House Prices
- Algorithm: StackingClassifier/StackingRegressor
- Type: Supervised

## Week 43 - Feature Engineering Challenge
- Model: Win via features more than model changes
- Libraries/Frameworks: scikit-learn, category_encoders
- Dataset: Kaggle - Santander Customer Transaction
- Algorithm: LightGBM with advanced encodings
- Type: Supervised

## Week 44 - Calibration and Probabilities
- Model: Build a well-calibrated classifier
- Libraries/Frameworks: scikit-learn
- Dataset: Any binary dataset (e.g., Telco Churn)
- Algorithm: Platt scaling or Isotonic regression
- Type: Supervised

## Week 45 - Model Interpretability (Tabular)
- Model: Explain predictions
- Libraries/Frameworks: shap, lime, scikit-learn
- Dataset: Adult or Churn
- Algorithm: Tree-based model + SHAP explanations
- Type: Supervised

## Week 46 - Computer Vision: Self-Supervised Pretraining (Small)
- Model: Learn image features without labels
- Libraries/Frameworks: PyTorch, lightly or solo-learn
- Dataset: STL-10 (unlabeled split)
- Algorithm: SimCLR (contrastive learning)
- Type: Unsupervised (self-supervised)

## Week 47 - NLP: Sentence Embeddings
- Model: Universal sentence encoder fine-tuning
- Libraries/Frameworks: sentence-transformers
- Dataset: STSbenchmark or NLI datasets (HF Datasets)
- Algorithm: Siamese/Bi-Encoder fine-tuning
- Type: Supervised

## Week 48 - Time Series: Anomaly Detection
- Model: Detect anomalies in sensor series
- Libraries/Frameworks: PyOD, scikit-learn
- Dataset: Numenta Anomaly Benchmark (NAB)
- Algorithm: LOF or IsolationForest on rolling windows
- Type: Unsupervised

## Week 49 - Time Series: Multivariate LSTM
- Model: Forecast multivariate signals
- Libraries/Frameworks: TensorFlow/Keras or PyTorch
- Dataset: UCI - Gas Sensor Array or M4 subset
- Algorithm: LSTM/GRU sequence-to-sequence
- Type: Supervised

## Week 50 - Recommenders: Learning-to-Rank
- Model: Rank items per user/query
- Libraries/Frameworks: xgboost, lightgbm (lambdarank)
- Dataset: MSLR-WEB10K (Microsoft LETOR) or MovieLens with pairwise samples
- Algorithm: LambdaMART
- Type: Supervised

## Week 51 - Tabular: AutoML Baseline
- Model: Automated model search
- Libraries/Frameworks: auto-sklearn or H2O AutoML
- Dataset: Any mid-size tabular (Adult/Churn)
- Algorithm: AutoML (ensembles)
- Type: Supervised

## Week 52 - End-to-End MLOps Packaging
- Model: Package the best model for serving
- Libraries/Frameworks: scikit-learn/torch + FastAPI, pydantic, Docker
- Dataset: Use a previously built model
- Algorithm: N/A (serving/inference pipeline)
- Type: Supervised (serving an existing supervised model)

Getting Started
1. Create a virtual environment and pin versions in requirements.txt.
2. For each week, create a notebook or script under notebooks/week-XX-... or src/week_XX/.
3. Use consistent random seeds and clearly record metrics.
4. Save trained artifacts to models/ and write a short reports/week-XX.md with results and learnings.

Happy building!
