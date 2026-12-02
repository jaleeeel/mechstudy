CREATE TABLE IF NOT EXISTS quiz_questions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    subject VARCHAR(100) NOT NULL,
    question_text TEXT NOT NULL,
    option_a TEXT NOT NULL,
    option_b TEXT NOT NULL,
    option_c TEXT NOT NULL,
    option_d TEXT NOT NULL,
    correct_option CHAR(1) NOT NULL,
    explanation TEXT NOT NULL,
    INDEX idx_quiz_subject (subject)
);

INSERT INTO quiz_questions
    (subject, question_text, option_a, option_b, option_c, option_d, correct_option, explanation)
VALUES
    ('Engineering Mechanics', 'A 10 N force acts perpendicular to a 2 m lever arm. What is the moment about the pivot?', '5 N·m', '12 N·m', '20 N·m', '0.2 N·m', 'C', 'For a perpendicular force, M = F r = 10 × 2 = 20 N·m.'),
    ('Engineering Mechanics', 'A 4 kg object accelerates at 3 m/s². What is the resultant force?', '1.33 N', '7 N', '12 N', '24 N', 'C', 'Newton''s second law gives F = ma = 4 × 3 = 12 N.'),
    ('Engineering Mechanics', 'A body starts at 0 m/s and accelerates at 2 m/s² for 4 s. What is its final speed?', '2 m/s', '6 m/s', '8 m/s', '16 m/s', 'C', 'Using v = u + at, v = 0 + 2 × 4 = 8 m/s.'),
    ('Strength of Materials', 'A 1000 N tensile force acts on an area of 100 mm². What is the normal stress?', '1 N/mm²', '10 N/mm²', '100 N/mm²', '100,000 N/mm²', 'B', 'Normal stress is force divided by area: 1000 / 100 = 10 N/mm².'),
    ('Strength of Materials', 'A 1 m bar elongates by 0.5 mm. What is its normal strain?', '0.0005', '0.005', '0.05', '500', 'A', 'Strain = change in length / original length = 0.0005 m / 1 m = 0.0005.'),
    ('Strength of Materials', 'A material has stress 100 MPa and strain 0.0005. What is Young''s modulus?', '0.2 GPa', '20 GPa', '200 GPa', '500 GPa', 'C', 'Hooke''s law gives E = stress / strain = 100 MPa / 0.0005 = 200,000 MPa = 200 GPa.'),
    ('Thermodynamics', 'How much heat is needed to raise 2 kg of a substance by 10 K if cₚ = 4 kJ/(kg·K)?', '8 kJ', '40 kJ', '80 kJ', '800 kJ', 'C', 'Q = m cₚ ΔT = 2 × 4 × 10 = 80 kJ.'),
    ('Thermodynamics', 'An engine receives 500 kJ of heat and produces 150 kJ of work. What is its thermal efficiency?', '15%', '30%', '35%', '70%', 'B', 'Thermal efficiency is work output divided by heat input: 150 / 500 = 0.30 = 30%.'),
    ('Thermodynamics', 'For a fixed mass of ideal gas at constant temperature, what happens to pressure if volume is halved?', 'It is halved', 'It doubles', 'It is unchanged', 'It becomes zero', 'B', 'Boyle''s law gives P V = constant at fixed temperature, so halving the volume doubles the pressure.'),
    ('Fluid Mechanics', 'What is the flow rate through a pipe with area 0.01 m² and average speed 3 m/s?', '0.003 m³/s', '0.03 m³/s', '0.3 m³/s', '3 m³/s', 'B', 'Volumetric flow rate Q = A v = 0.01 × 3 = 0.03 m³/s.'),
    ('Fluid Mechanics', 'What is the gauge pressure 2 m below fresh water? Use ρ = 1000 kg/m³ and g = 9.81 m/s².', '1.96 kPa', '19.62 kPa', '196.2 kPa', '981 kPa', 'B', 'Hydrostatic pressure p = ρ g h = 1000 × 9.81 × 2 = 19,620 Pa = 19.62 kPa.'),
    ('Fluid Mechanics', 'For steady incompressible flow in a horizontal pipe, if the fluid speed increases, what happens to its static pressure?', 'It increases', 'It decreases', 'It is always unchanged', 'It becomes atmospheric', 'B', 'Bernoulli''s equation at equal elevation requires a higher velocity head to be balanced by a lower static pressure.');
