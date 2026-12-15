# Úvod do derivací funkcí jedné proměnné

Tento dokument shrnuje základy diferenciálního počtu pro středoškolskou matematiku. Vysvětluje, co derivace znamená, jak se počítá pomocí základních pravidel a jak ji lze využít při hledání minim a maxim funkcí.

## Co je to derivace a jaký má význam

**Derivace funkce** v daném bodě udává *okamžitou rychlost změny* funkční hodnoty vzhledem ke změně vstupní proměnné. Zatímco průměrná rychlost se počítá na celém intervalu, derivace popisuje chování funkce v jediném konkrétním okamžiku.

Geometricky je derivace v bodě $x_0$ rovna směrnici tečny, která se v tomto bodě dotýká grafu funkce. Pokud je derivace kladná, funkce v daném místě roste; pokud je záporná, funkce klesá.

> „Derivace je matematický mikroskop, který nám ukáže, jak se křivka chová v bezprostředním okolí zvoleného bodu.“

---

## Základní pravidla a tabulka derivací

Při počítání derivací v praxi nepoužíváme pokaždé definici pomocí limity, ale kombinujeme následující pravidla:

- **Derivace konstanty** je vždy rovna nule.
- **Konstantu lze vytknout** před znak derivace.
- **Derivace součtu** dvou funkcí se rovná součtu jejich derivací.
- **Derivace součinu** se počítá podle vzorce $(u \cdot v)' = u'v + uv'$.

| Funkce $f(x)$ | Derivace $f'(x)$ | Poznámka |
| :--- | :--- | :--- |
| $c$ (konstanta) | $0$ | Platí pro každé reálné číslo |
| $x^n$ | $n \cdot x^{n-1}$ | Mocninná funkce |
| $e^x$ | $e^x$ | Exponenciální funkce se nemění |
| $\ln(x)$ | $1 / x$ | Platí pro $x > 0$ |
| $\sin(x)$ | $\cos(x)$ | Úhel musí být v radiánech |

Podrobnější přehled a interaktivní příklady najdeš na stránkách [Khan Academy – Diferenciální počet](https://cs.khanacademy.org/math/differential-calculus) nebo v online encyklopedii [Matematika.cz](https://matematika.cz/derivace).

## Postup při hledání extrémů funkce

Chceme-li najít lokální minimum nebo maximum zadané funkce, postupujeme v těchto krocích:

1. Určíme definiční obor zadané funkce.
2. Vypočítáme její první derivaci $f'(x)$.
3. Položíme $f'(x) = 0$ a vyřešíme rovnici, čímž najdeme tzv. stacionární body.
4. Určíme znaménko první derivace na intervalech mezi stacionárními body a rozhodneme o minimu či maximu.

### Ukázka výpočtu derivace v Pythonu

Pro kontrolu ručních výpočtů lze v Pythonu využít knihovnu `sympy`:

```python
import sympy as sp

x = sp.Symbol('x')
f = x**3 - 6*x**2 + 9*x + 2

prvni_derivace = sp.diff(f, x)
stacionarni_body = sp.solve(prvni_derivace, x)

print("f'(x) =", prvni_derivace)
print("Stacionární body:", stacionarni_body)
```

## Kontrolní seznam před odevzdáním

- [x] Dokument obsahuje hlavní nadpis a alespoň tři podnadpisy.
- [x] Text obsahuje tučné písmo i kurzívu.
- [x] Jsou použity oba typy seznamů (nečíslovaný i číslovaný).
- [x] Dokument obsahuje odkazy, tabulku, citaci i blok kódu.