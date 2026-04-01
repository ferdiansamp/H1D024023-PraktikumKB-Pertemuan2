import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

suhu = ctrl.Antecedent(np.arange(0, 40), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 100), 'kelembapan')
kecepatan = ctrl.Consequent(np.arange(0, 100), 'kecepatan')

suhu['dingin'] = fuzz.zmf(suhu.universe, 0, 20)
suhu['hangat'] = fuzz.pimf(suhu.universe, 0, 20, 20, 40)
suhu['panas'] = fuzz.smf(suhu.universe, 20, 40)

kelembapan['rendah'] = fuzz.trapmf(kelembapan.universe, [0, 0, 10, 30])
kelembapan['sedang'] = fuzz.trimf(kelembapan.universe, [20, 50, 80])
kelembapan['tinggi'] = fuzz.trapmf(kelembapan.universe, [70, 90, 100, 100])

kecepatan['pelan'] = fuzz.trapmf(kecepatan.universe, [0, 0, 10, 30])
kecepatan['sedang'] = fuzz.trimf(kecepatan.universe, [20, 50, 80])
kecepatan['cepat'] = fuzz.trapmf(kecepatan.universe, [70, 90, 100, 100])

# suhu.view()
# kelembapan.view()
# kecepatan.view()
# input("asdfasd")

aturan1 = ctrl.Rule(suhu['dingin'] & kelembapan['tinggi'], kecepatan['pelan'])
aturan2 = ctrl.Rule(suhu['dingin'] & kelembapan['sedang'], kecepatan['pelan'])
aturan3 = ctrl.Rule(suhu['hangat'] & kelembapan['tinggi'], kecepatan['pelan'])
aturan4 = ctrl.Rule(suhu['dingin'] & kelembapan['rendah'], kecepatan['sedang'])
aturan5 = ctrl.Rule(suhu['hangat'] & kelembapan['sedang'], kecepatan['sedang'])
aturan6 = ctrl.Rule(suhu['panas'] & kelembapan['tinggi'], kecepatan['sedang'])
aturan7 = ctrl.Rule(suhu['hangat'] & kelembapan['rendah'], kecepatan['cepat'])
aturan8 = ctrl.Rule(suhu['panas'] & kelembapan['rendah'], kecepatan['cepat'])
aturan9 = ctrl.Rule(suhu['panas'] & kelembapan['sedang'], kecepatan['cepat'])

engine = ctrl.ControlSystem([aturan1, aturan2, aturan3, aturan4, aturan5, aturan6, aturan7, aturan8, aturan9])
system = ctrl.ControlSystemSimulation(engine)

system.input['suhu'] = 20
system.input['kelembapan'] = 40
system.compute()
print(system.output['kecepatan'])
kecepatan.view(sim=system)
input("Tekan ENTER untuk melanjutkan")
