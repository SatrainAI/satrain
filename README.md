![Satrain · سطرين](assets/banner.png)

<div dir="rtl">

**قدّيش رح تكلّفني هالورقة؟**

إذا قالولك إنو استخراج الورقة بـ١٠٠ دولار، اسأل شو داخل بالسعر. الترجمة والتصديق والشحن ورجعة الأصل ممكن يكون لكل وحدة منها حساب لحال.

سطرين بيساعدك تجمع التكاليف بكل عملة، وتعرف شو ضلّ لازم تسأل عنه قبل ما تدفع. ما في داعي تحمّل أوراقك أو تكتب اسمك.

[دليل الاستخدام بالعربي](AR.md)

</div>

## What will this document actually cost?

A quote for a Syrian civil record can leave out the cost of getting it accepted abroad. Satrain adds up the known charges in each currency and shows you which questions are still open.

It runs locally with Python 3.10 or later. No sign-up, network access or document upload.

```sh
python fees.py --example
```

The example has a $100 document fee, $20 for translation, $25 for authentication and $55 for shipping. A separate destination fee is listed in euros.

| Known amounts | Still to check |
|---|---|
| USD 200.00 and EUR 32.00 | Handling, return postage and other charges |

These numbers illustrate the calculation. Ask the provider for a current itemized quote and the receiving office what it will accept. A second copy and a second original may have different uses.

## Check your own quote

Run `python fees.py --template` to see the categories. For a minimal example in PowerShell, Bash or zsh, run

```sh
echo '{"document":"USD 100","translation":"included","outbound":"USD 55"}' | python fees.py --stdin
```

Enter a currency code, a space and an amount with up to ten whole digits and two decimal places. Arabic numerals such as `USD ٥٥٫٥٠` also work. Omit thousands separators. Supported labels are USD, EUR, GBP, TRY, CAD, AUD, AED, SAR and SYP.

- Use `included` when you have already counted the fee in a bundle.
- Use `not_needed` for a service you've confirmed you don't need.
- Leave a cost out or use `unknown` when you still need a quote.

The tool keeps currencies separate. Check the currency, denomination, exchange rate and payment method with the provider. Compare different quotes by running each separately. Never enter names, ID numbers, addresses or document contents.

## Before mailing an original

Ask the receiving office which document it accepts, who must issue it and whether a translation or legalisation is required. For the Germany route, see the German Embassy in Beirut’s [Arabic guidance](https://beirut.diplo.de/lb-ar/service/beglaubigungen-legalisationen/2557850-2557850) and [postal instructions in German](https://beirut.diplo.de/lb-de/service/2544944-2544944). Other destinations have their own rules.

## Project scope

Satrain is an independent project for Syrians at home and abroad. We're working on Arabic legal research tools and practical help with paperwork. The broader legal skill collection is still under review. This repository does not accept cases, provide legal advice or submit applications.

**Please keep personal documents and case details off GitHub**, including in comments, pull requests and screenshots. Use invented examples for testing.

Run `python -B -m unittest -v` to check the calculator. [Artwork and type credits](assets/CREDITS.md).

## License

Satrain's original code and agent instructions published in this repository are licensed under [Apache 2.0](LICENSE). The Satrain name, logos, banner and other brand artwork are excluded. Third-party material and linked legal texts remain subject to their own terms.
