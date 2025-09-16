import streamlit as st

def generate_arithmetic_sequence(first_term, common_difference, num_terms):
    """
    Generate an arithmetic sequence given the first term, common difference, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_difference (float): The common difference between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: A list containing the arithmetic sequence
    """
    sequence = []
    for i in range(num_terms):
        term = first_term + (i * common_difference)
        sequence.append(term)
    return sequence

def main():
    # Set page title and header
    st.title("Arithmetic Sequence Generator")
    st.markdown("Generate an arithmetic sequence by providing the first term, common difference, and number of terms.")
    
    # Create input section
    st.header("Input Parameters")
    
    # Create columns for better layout
    col1, col2 = st.columns(2)
    
    with col1:
        # Input for first term
        first_term = st.number_input(
            "First Term (a₁)",
            value=1.0,
            step=1.0,
            help="The first term of the arithmetic sequence"
        )
        
        # Input for common difference
        common_difference = st.number_input(
            "Common Difference (d)",
            value=1.0,
            step=1.0,
            help="The constant difference between consecutive terms"
        )
    
    with col2:
        # Input for number of terms
        num_terms = st.number_input(
            "Number of Terms (n)",
            min_value=1,
            value=10,
            step=1,
            help="The number of terms to generate (must be positive)"
        )
    
    # Add some spacing
    st.markdown("---")
    
    # Validate inputs and generate sequence
    if num_terms > 0:
        # Generate the arithmetic sequence
        sequence = generate_arithmetic_sequence(first_term, common_difference, num_terms)
        
        # Display results section
        st.header("Generated Arithmetic Sequence")
        
        # Show the formula
        st.markdown(f"**Formula:** aₙ = {first_term} + (n-1) × {common_difference}")
        
        # Display sequence information
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("First Term", f"{first_term}")
        with col2:
            st.metric("Common Difference", f"{common_difference}")
        with col3:
            st.metric("Number of Terms", f"{num_terms}")
        
        # Display the sequence
        st.subheader("Sequence Terms:")
        
        # Format the sequence for display
        if num_terms <= 20:
            # For smaller sequences, display all terms in a formatted way
            sequence_str = ", ".join([f"{term}" for term in sequence])
            st.write(f"**{sequence_str}**")
        else:
            # For larger sequences, display first few, last few, and indicate truncation
            first_few = sequence[:5]
            last_few = sequence[-5:]
            first_str = ", ".join([f"{term}" for term in first_few])
            last_str = ", ".join([f"{term}" for term in last_few])
            st.write(f"**{first_str}, ..., {last_str}**")
            st.info(f"Showing first 5 and last 5 terms of {num_terms} total terms")
        
        # Show detailed breakdown for smaller sequences
        if num_terms <= 10:
            st.subheader("Term-by-Term Breakdown:")
            breakdown_data = []
            for i, term in enumerate(sequence, 1):
                calculation = f"{first_term} + ({i-1}) × {common_difference} = {term}"
                breakdown_data.append({
                    "Position (n)": i,
                    "Calculation": calculation,
                    "Value": term
                })
            
            st.table(breakdown_data)
        
        # Additional information
        if num_terms > 1:
            st.subheader("Sequence Properties:")
            sum_of_sequence = sum(sequence)
            last_term = sequence[-1]
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Last Term", f"{last_term}")
                st.metric("Sum of All Terms", f"{sum_of_sequence}")
            with col2:
                # Show the sum formula
                st.markdown(f"**Sum Formula:** S = n/2 × (first term + last term)")
                st.markdown(f"**S = {num_terms}/2 × ({first_term} + {last_term}) = {sum_of_sequence}**")
    
    else:
        st.error("Number of terms must be a positive integer!")
    
    # Add information section
    st.markdown("---")
    st.subheader("About Arithmetic Sequences")
    st.markdown("""
    An arithmetic sequence is a sequence of numbers where the difference between consecutive terms is constant.
    
    **Key Properties:**
    - **First term (a₁):** The starting value of the sequence
    - **Common difference (d):** The constant value added to each term to get the next term
    - **General term formula:** aₙ = a₁ + (n-1) × d
    - **Sum formula:** S = n/2 × (2a₁ + (n-1) × d) or S = n/2 × (first term + last term)
    
    **Examples:**
    - 2, 5, 8, 11, 14, ... (first term = 2, common difference = 3)
    - 10, 7, 4, 1, -2, ... (first term = 10, common difference = -3)
    """)

if __name__ == "__main__":
    main()
