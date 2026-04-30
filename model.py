", width=100)
    st.success("Tip: Start with the 'Iris Flower Classification' to learn the basics!")

# --- PAGE 2: IRIS CLASSIFICATION ---
elif selection == "1. Iris Flower Classification (Beginner)":
    st.title("🌸 Iris Flower Classification")
    st.subheader("Topic: Supervised Learning (Classification)")
    
    # 1. Concept
    with st.expander("📖 What is this project about?", expanded=True):
        st.write("""
        **Goal:** Teach a computer to identify the species of an Iris flower (Setosa, Versicolor, Virginica) 
        based on its measurements (Sepal Length, Sepal Width, Petal Length, Petal Width).
        
        **Key Algorithms:** K-Nearest Neighbors (KNN), Decision Trees, or Logistic Regression.
        **Dataset:** The famous 'Iris Dataset' included in Scikit-Learn.
        """)

    # 2. The Code Logic
    st.subheader("💻 Key Code Snippet")
    code_snippet = '''
from sklearn import datasets
from sklearn.neighbors import KNeighborsClassifier

# 1. Load Data
iris = datasets.load_iris()
X = iris.data  # Features (measurements)
y = iris.target # Labels (species)

# 2. Initialize Model (K-Nearest Neighbors)
model = KNeighborsClassifier(n_neighbors=3)

# 3. Train Model
model.fit(X, y)

# 4. Predict (Example: [5.1, 3.5, 1.4, 0.2])
prediction = model.predict([[5.1, 3.5, 1.4, 0.2]])
    '''
    st.code(code_snippet, language='python')

    # 3. Interactive Demo
    st.subheader("🎮 Live Demo: Try it yourself!")
    
    col1, col2 = st.columns(2)
    with col1:
        sepal_l = st.slider("Sepal Length (cm)", 4.0, 8.0, 5.8)
        sepal_w = st.slider("Sepal Width (cm)", 2.0, 4.5, 3.0)
    with col2:
        petal_l = st.slider("Petal Length (cm)", 1.0, 7.0, 4.3)
        petal_w = st.slider("Petal Width (cm)", 0.1, 2.5, 1.3)

    if st.button("Predict Species"):
        # Simple logic for demo purposes (simulating a trained model)
        # In a real app, you would load a pickle file here.
        if petal_w < 1.0:
            prediction = "Setosa"
            st.success(f"The model predicts: **Iris-{prediction}**")
            st.balloons()
        elif petal_w > 1.7:
            prediction = "Virginica"
            st.warning(f"The model predicts: **Iris-{prediction}**")
        else:
            prediction = "Versicolor"
            st.info(f"The model predicts: **Iris-{prediction}**")

# --- PAGE 3: HOUSE PRICE PREDICTION ---
elif selection == "2. House Price Prediction (Regression)":
    st.title("🏡 House Price Prediction")
    st.subheader("Topic: Supervised Learning (Regression)")
    
    st.markdown("""
    **Challenge:** Predict the selling price of a house based on features like square footage, number of bedrooms, and location.
    
    **Why it matters:** This introduces you to *Linear Regression*, the foundation of predicting continuous numbers.
    """)
    
    st.warning("⚠️ Common Pitfall: Not handling missing values in the dataset (Data Cleaning).")
    
    st.subheader("📊 Visualizing the Data Relation")
    # Generate fake data for visualization
    size = np.random.randint(500, 3500, 50)
    price = size * 100 + np.random.randint(-20000, 20000, 50)
    
    chart_data = pd.DataFrame({'Size (Sq Ft)': size, 'Price ($)': price})
    st.scatter_chart(chart_data, x='Size (Sq Ft)', y='Price ($)')
    st.caption("Plot showing the linear relationship between House Size and Price.")

# --- PAGE 4: SPAM DETECTOR ---
elif selection == "3. Spam Email Detector (NLP)":
    st.title("📧 Spam Email Detector")
    st.subheader("Topic: Natural Language Processing (NLP)")
    
    st.write("This project uses text analysis to classify emails as 'Spam' or 'Ham' (Not Spam).")
    
    with st.expander("See Project Pipeline Steps"):
        st.write("""
        1. **Data Collection:** Kaggle SMS Spam Dataset.
        2. **Preprocessing:** Remove stopwords (the, is, at), punctuation, and convert to lowercase.
        3. **Vectorization:** Convert text to numbers using `CountVectorizer` or `TF-IDF`.
        4. **Model:** Naive Bayes Classifier (works best for text).
        """)

# --- PAGE 5: DIGIT RECOGNITION ---
elif selection == "4. Handwritten Digit Recognition (Deep Learning)":
    st.title("🔢 Handwritten Digit Recognition")
    st.subheader("Topic: Deep Learning (CNN)")
    
    st.info("This is often called the 'Hello World' of Deep Learning.")
    st.write("It uses the **MNIST Dataset** containing 60,000 images of handwritten numbers.")
    
    st.subheader("Architecture Diagram")
    st.graphviz_chart('''
    digraph {
        rankdir=LR;
        Input_Image -> Convolution_Layer;
        Convolution_Layer -> Pooling_Layer;
        Pooling_Layer -> Flatten_Layer;
        Flatten_Layer -> Dense_Layer;
        Dense_Layer -> Output_0_to_9;
    }
    ''')

# --- FOOTER ---
st.sidebar.markdown("---")
st.sidebar.write("Developed by Final Year CSE")