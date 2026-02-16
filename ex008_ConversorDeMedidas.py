from pandas.core.config_init import data_manager_doc

m = float(input('Digite um número para converter em centímetros e milímetros '))
km = m/1000
hm = m/100
dam = m/10
dm = m * 10
cm = m * 100
mm = m * 1000
print('{} metros são {}kilometros, {}hectômetros, {}decâmetros, {}decímetros {:.0f}centímetros e {:.0f}milímetros' .format(m, km, hm, dam, dm, cm, mm))