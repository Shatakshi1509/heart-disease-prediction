import React from 'react';

const doctors = [
    { name: 'Dr. S.K. Agarwal', hospital: 'Apollo Gleneagles', phone: '+91-94333-65039', link: 'https://www.apollohospitals.com/' },
    { name: 'Dr. P.K. Hazra', hospital: 'AMRI Hospitals (Manipal)', phone: '+91-98300-32958', link: 'https://www.manipalhospitals.com/' },
    { name: 'Dr. Rabin Chakraborty', hospital: 'Medica Super Specialty', phone: '+91-98363-70453', link: 'https://www.medicahospitals.in/' },
    { name: 'Dr. A.K. Bardhan', hospital: 'Apollo Gleneagles', phone: '+91-33-2320-3040', link: 'https://www.apollohospitals.com/' },
    { name: 'Dr. Shuvanan Ray', hospital: 'Fortis Hospital', phone: '+91-98730-31104', link: 'https://www.fortishealthcare.com/' },
];

const ResultDisplay = ({ result, onReset }) => {
    const isPositive = result.prediction === 1;

    return (
        <div id="result-display" className="bg-white p-8 rounded-3xl shadow-xl w-full max-w-4xl border border-slate-100 animate-fade-in transition-all hover:shadow-2xl">
            <h2 className={`text-4xl font-extrabold text-center mb-4 ${isPositive ? 'text-red-500' : 'text-green-500'}`}>
                {isPositive ? 'High Risk Detected' : 'Low Risk Detected'}
            </h2>

            <p className="text-slate-600 text-center text-lg mb-8 font-light">
                AI Confidence Score: <span className={`font-bold text-2xl ${isPositive ? 'text-red-500' : 'text-green-500'}`}>
                    {isPositive ? (result.probability * 100).toFixed(1) : ((1 - result.probability) * 100).toFixed(1)}%
                </span>
            </p>

            {isPositive ? (
                <div>
                    <div className="bg-red-50 border border-red-100 rounded-xl p-6 mb-8">
                        <div className="flex items-center justify-center gap-2 mb-2">
                            <span className="text-2xl">⚠️</span>
                            <h3 className="text-red-800 font-bold text-lg">Immediate Attention Recommended</h3>
                        </div>
                        <p className="text-red-600 text-center font-medium">
                            Our analysis suggests a high probability of heart disease. Please consult a specialist immediately.
                        </p>
                    </div>

                    <h3 className="text-xl font-bold text-slate-800 mb-6 px-2 border-l-4 border-red-500 ml-1">Top Cardiologists in Kolkata</h3>

                    <div className="grid gap-6 md:grid-cols-2">
                        {doctors.map((doc, index) => (
                            <div key={index} className="group bg-white p-5 rounded-2xl border border-slate-200 hover:border-red-200 hover:shadow-lg transition-all duration-300 transform hover:-translate-y-1">
                                <div className="mb-4">
                                    <h3 className="text-xl font-bold text-slate-800 group-hover:text-red-600 transition-colors">{doc.name}</h3>
                                    <p className="text-slate-500 text-sm font-medium">{doc.hospital}</p>
                                </div>

                                <div className="flex flex-col gap-3 mt-auto">
                                    <a href={doc.link} target="_blank" rel="noopener noreferrer" className="flex items-center justify-center gap-2 bg-red-500 hover:bg-red-600 text-white py-2 px-4 rounded-lg font-bold transition-colors text-sm shadow-md shadow-red-200">
                                        <span>🌐</span> Visit Website
                                    </a>
                                </div>
                            </div>
                        ))}
                    </div>
                </div>
            ) : (
                <div>
                    <div className="bg-green-50 border border-green-100 rounded-xl p-6 mb-8">
                        <div className="flex items-center justify-center gap-2 mb-2">
                            <span className="text-2xl">✅</span>
                            <h3 className="text-green-800 font-bold text-lg">Heart Health Looks Good</h3>
                        </div>
                        <p className="text-green-600 text-center font-medium">
                            Great news! Your indicators suggest a low risk of heart disease. Keep up the healthy lifestyle.
                        </p>
                    </div>

                    <h3 className="text-xl font-bold text-slate-800 mb-6 px-2 border-l-4 border-green-500 ml-1">Healthy Lifestyle Suggestions</h3>
                    <ul className="space-y-4">
                        {[
                            'Maintain a balanced diet rich in fruits and vegetables.',
                            'Exercise regularly (at least 30 mins a day).',
                            'Avoid smoking and limit alcohol consumption.',
                            'Manage stress through yoga or meditation.',
                            'Monitor your blood pressure and cholesterol periodically.'
                        ].map((item, i) => (
                            <li key={i} className="flex items-start gap-3 text-slate-600 bg-slate-50 p-3 rounded-lg border border-slate-100">
                                <span className="text-green-500 font-bold">•</span>
                                <span>{item}</span>
                            </li>
                        ))}
                    </ul>
                </div>
            )}

            <button onClick={onReset} className="mt-10 w-full bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold py-4 px-6 rounded-xl transition duration-200 flex items-center justify-center gap-2">
                <span>🔄</span> Check Another Patient
            </button>
        </div>
    );
};

export default ResultDisplay;
