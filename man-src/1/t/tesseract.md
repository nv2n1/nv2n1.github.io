---

title: "tesseract(1)"
name: "tesseract"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tesseract/"
description: "tesseract – command-line OCR engine"
---

<p>tesseract – command-line OCR engine</p> <h2>SYNOPSIS</h2>
<pre><code>tesseract FILE OUTPUTBASE [OPTIONS]...
    [CONFIGFILE]...</code></pre><h2>DESCRIPTION</h2>
<p><a href="/docs/linux/man/1-tesseract/">tesseract</a>(1) is a commercial quality OCR engine originally developed at HP between 1985 and 1995. In 1995, this engine was among the top 3 evaluated by UNLV. It was open-sourced by HP and UNLV in 2005, and has been developed at Google until 2018.</p> <h2>IN/OUT ARGUMENTS</h2>
<p><i>FILE</i></p>
<p>The name of the input file. This can either be an image file or a text file.</p><p>Most image file formats (anything readable by Leptonica) are supported.</p>
<p>A text file lists the names of all input images (one image name per line). The results will be combined in a single file for each output file format (txt, pdf, hocr, xml).</p>
<p>If <i>FILE</i> is stdin or - then the standard input is used.</p> <p><i>OUTPUTBASE</i></p>
<p>The basename of the output file (to which the appropriate extension will be appended). By default the output will be a text file with .txt added to the basename unless there are one or more parameters set which explicitly specify the desired output.</p><p>If <i>OUTPUTBASE</i> is stdout or - then the standard output is used.</p> <h2>OPTIONS</h2>
<p><b>-c</b> <i>CONFIGVAR=VALUE</i></p>
<p>Set value for parameter <i>CONFIGVAR</i> to VALUE. Multiple <b>-c</b> arguments are allowed.</p>
<p><b>--dpi</b> <i>N</i></p>
<p>Specify the resolution <i>N</i> in DPI for the input image(s). A typical value for <i>N</i> is 300. Without this option, the resolution is read from the metadata included in the image. If an image does not include that information, Tesseract tries to guess it.</p>
<p><b>-l</b> <i>LANG</i>, <b>-l</b> <i>SCRIPT</i></p>
<p>The language or script to use. If none is specified, eng (English) is assumed. Multiple languages may be specified, separated by plus characters. Tesseract uses 3-character ISO 639-2 language codes (see <b>LANGUAGES AND SCRIPTS</b>).</p>
<p><b>--psm</b> <i>N</i></p>
<p>Set Tesseract to only run a subset of layout analysis and assume a certain form of image. The options for <i>N</i> are:</p> <pre>0 = Orientation and script detection (OSD) only.
1 = Automatic page segmentation with OSD.
2 = Automatic page segmentation, but no OSD, or OCR. (not implemented)
3 = Fully automatic page segmentation, but no OSD. (Default)
4 = Assume a single column of text of variable sizes.
5 = Assume a single uniform block of vertically aligned text.
6 = Assume a single uniform block of text.
7 = Treat the image as a single text line.
8 = Treat the image as a single word.
9 = Treat the image as a single word in a circle.
10 = Treat the image as a single character.
11 = Sparse text. Find as much text as possible in no particular order.
12 = Sparse text with OSD.
13 = Raw line. Treat the image as a single text line,
     bypassing hacks that are Tesseract-specific.</pre> <p><b>--oem</b> <i>N</i></p>
<p>Specify OCR Engine mode. The options for <i>N</i> are:</p> <pre>0 = Original Tesseract only.
1 = Neural nets LSTM only.
2 = Tesseract + LSTM.
3 = Default, based on what is available.</pre> <p><b>--tessdata-dir</b> <i>PATH</i></p>
<p>Specify the location of tessdata path.</p>
<p><b>--user-patterns</b> <i>FILE</i></p>
<p>Specify the location of user patterns file.</p>
<p><b>--user-words</b> <i>FILE</i></p>
<p>Specify the location of user words file.</p>
<p><i>CONFIGFILE</i></p>
<p>The name of a config to use. The name can be a file in tessdata/configs or tessdata/tessconfigs, or an absolute or relative file path. A config is a plain text file which contains a list of parameters and their values, one per line, with a space separating parameter from value.</p><p>Interesting config files include:</p>

<p>•<b>alto</b> — Output in ALTO format (<i>OUTPUTBASE</i>.xml).</p>

<p>•<b>hocr</b> — Output in hOCR format (<i>OUTPUTBASE</i>.hocr).</p>

<p>•<b>page</b> — Output in PAGE format (<i>OUTPUTBASE</i>.page.xml). The output can be customized with the flags: page_xml_polygon — Create polygons instead of bounding boxes (default: true) page_xml_level — Create the PAGE file on 0=linelevel or 1=wordlevel (default: 0)</p>

<p>•<b>pdf</b> — Output PDF (<i>OUTPUTBASE</i>.pdf).</p>

<p>•<b>tsv</b> — Output TSV (<i>OUTPUTBASE</i>.tsv).</p>

<p>•<b>txt</b> — Output plain text (<i>OUTPUTBASE</i>.txt).</p>

<p>•<b>get.images</b> — Write processed input images to file (<i>OUTPUTBASE</i>.processedPAGENUMBER.tif).</p>

<p>•<b>logfile</b> — Redirect debug messages to file (tesseract.log).</p>

<p>•<b>lstm.train</b> — Output files used by LSTM training (<i>OUTPUTBASE</i>.lstmf).</p>

<p>•<b>makebox</b> — Write box file (<i>OUTPUTBASE</i>.box).</p>

<p>•<b>quiet</b> — Redirect debug messages to <i>/dev/null</i>.</p> <p>It is possible to select several config files, for example tesseract image.png demo alto hocr pdf txt will create four output files demo.alto, demo.hocr, demo.pdf and demo.txt with the OCR results.</p>
<p><b>Nota bene:</b> The options <b>-l</b> <i>LANG</i>, <b>-l</b> <i>SCRIPT</i> and <b>--psm</b> <i>N</i> must occur before any <i>CONFIGFILE</i>.</p> <h2>SINGLE OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show help message.</p>
<p><b>--help-extra</b></p>
<p>Show extra help for advanced users.</p>
<p><b>--help-psm</b></p>
<p>Show page segmentation modes.</p>
<p><b>--help-oem</b></p>
<p>Show OCR Engine modes.</p>
<p><b>-v, --version</b></p>
<p>Returns the current version of the <a href="/docs/linux/man/1-tesseract/">tesseract</a>(1) executable.</p>
<p><b>--list-langs</b></p>
<p>List available languages for tesseract engine. Can be used with <b>--tessdata-dir</b> <i>PATH</i>.</p>
<p><b>--print-parameters</b></p>
<p>Print tesseract parameters.</p> <h2>LANGUAGES AND SCRIPTS</h2>
<p>To recognize some text with Tesseract, it is normally necessary to specify the language(s) or script(s) of the text (unless it is English text which is supported by default) using <b>-l</b> <i>LANG</i> or <b>-l</b> <i>SCRIPT</i>.</p>
<p>Selecting a language automatically also selects the language specific character set and dictionary (word list).</p>
<p>Selecting a script typically selects all characters of that script which can be from different languages. The dictionary which is included also contains a mix from different languages. In most cases, a script also supports English. So it is possible to recognize a language that has not been specifically trained for by using traineddata for the script it is written in.</p>
<p>More than one language or script may be specified by using +. Example: tesseract myimage.png myimage -l eng+deu+fra.</p>
<p><b>https://github.com/tesseract-ocr/tessdata_fast</b> provides fast language and script models which are also part of Linux distributions.</p>
<p>For Tesseract 4, tessdata_fast includes traineddata files for the following languages:</p>
<p><b>afr</b> (Afrikaans), <b>amh</b> (Amharic), <b>ara</b> (Arabic), <b>asm</b> (Assamese), <b>aze</b> (Azerbaijani), <b>aze_cyrl</b> (Azerbaijani - Cyrilic), <b>bel</b> (Belarusian), <b>ben</b> (Bengali), <b>bod</b> (Tibetan), <b>bos</b> (Bosnian), <b>bre</b> (Breton), <b>bul</b> (Bulgarian), <b>cat</b> (Catalan; Valencian), <b>ceb</b> (Cebuano), <b>ces</b> (Czech), <b>chi_sim</b> (Chinese simplified), <b>chi_tra</b> (Chinese traditional), <b>chr</b> (Cherokee), <b>cos</b> (Corsican), <b>cym</b> (Welsh), <b>dan</b> (Danish), <b>deu</b> (German), <b>deu_latf</b> (German Fraktur Latin), <b>div</b> (Dhivehi), <b>dzo</b> (Dzongkha), <b>ell</b> (Greek, Modern, 1453-), <b>eng</b> (English), <b>enm</b> (English, Middle, 1100-1500), <b>epo</b> (Esperanto), <b>equ</b> (Math / equation detection module), <b>est</b> (Estonian), <b>eus</b> (Basque), <b>fas</b> (Persian), <b>fao</b> (Faroese), <b>fil</b> (Filipino), <b>fin</b> (Finnish), <b>fra</b> (French), <b>frm</b> (French, Middle, ca.1400-1600), <b>fry</b> (West Frisian), <b>gla</b> (Scottish Gaelic), <b>gle</b> (Irish), <b>glg</b> (Galician), <b>grc</b> (Greek, Ancient, to 1453), <b>guj</b> (Gujarati), <b>hat</b> (Haitian; Haitian Creole), <b>heb</b> (Hebrew), <b>hin</b> (Hindi), <b>hrv</b> (Croatian), <b>hun</b> (Hungarian), <b>hye</b> (Armenian), <b>iku</b> (Inuktitut), <b>ind</b> (Indonesian), <b>isl</b> (Icelandic), <b>ita</b> (Italian), <b>ita_old</b> (Italian - Old), <b>jav</b> (Javanese), <b>jpn</b> (Japanese), <b>kan</b> (Kannada), <b>kat</b> (Georgian), <b>kat_old</b> (Georgian - Old), <b>kaz</b> (Kazakh), <b>khm</b> (Central Khmer), <b>kir</b> (Kirghiz; Kyrgyz), <b>kmr</b> (Kurdish Kurmanji), <b>kor</b> (Korean), <b>kor_vert</b> (Korean vertical), <b>lao</b> (Lao), <b>lat</b> (Latin), <b>lav</b> (Latvian), <b>lit</b> (Lithuanian), <b>ltz</b> (Luxembourgish), <b>mal</b> (Malayalam), <b>mar</b> (Marathi), <b>mkd</b> (Macedonian), <b>mlt</b> (Maltese), <b>mon</b> (Mongolian), <b>mri</b> (Maori), <b>msa</b> (Malay), <b>mya</b> (Burmese), <b>nep</b> (Nepali), <b>nld</b> (Dutch; Flemish), <b>nor</b> (Norwegian), <b>oci</b> (Occitan post 1500), <b>ori</b> (Oriya), <b>osd</b> (Orientation and script detection module), <b>pan</b> (Panjabi; Punjabi), <b>pol</b> (Polish), <b>por</b> (Portuguese), <b>pus</b> (Pushto; Pashto), <b>que</b> (Quechua), <b>ron</b> (Romanian; Moldavian; Moldovan), <b>rus</b> (Russian), <b>san</b> (Sanskrit), <b>sin</b> (Sinhala; Sinhalese), <b>slk</b> (Slovak), <b>slv</b> (Slovenian), <b>snd</b> (Sindhi), <b>spa</b> (Spanish; Castilian), <b>spa_old</b> (Spanish; Castilian - Old), <b>sqi</b> (Albanian), <b>srp</b> (Serbian), <b>srp_latn</b> (Serbian - Latin), <b>sun</b> (Sundanese), <b>swa</b> (Swahili), <b>swe</b> (Swedish), <b>syr</b> (Syriac), <b>tam</b> (Tamil), <b>tat</b> (Tatar), <b>tel</b> (Telugu), <b>tgk</b> (Tajik), <b>tha</b> (Thai), <b>tir</b> (Tigrinya), <b>ton</b> (Tonga), <b>tur</b> (Turkish), <b>uig</b> (Uighur; Uyghur), <b>ukr</b> (Ukrainian), <b>urd</b> (Urdu), <b>uzb</b> (Uzbek), <b>uzb_cyrl</b> (Uzbek - Cyrilic), <b>vie</b> (Vietnamese), <b>yid</b> (Yiddish), <b>yor</b> (Yoruba)</p>
<p>To use a non-standard language pack named foo.traineddata, set the TESSDATA_PREFIX environment variable so the file can be found at TESSDATA_PREFIX/tessdata/foo.traineddata and give Tesseract the argument <b>-l</b> foo.</p>
<p>For Tesseract 4, tessdata_fast includes traineddata files for the following scripts:</p>
<p><b>Arabic</b>, <b>Armenian</b>, <b>Bengali</b>, <b>Canadian_Aboriginal</b>, <b>Cherokee</b>, <b>Cyrillic</b>, <b>Devanagari</b>, <b>Ethiopic</b>, <b>Fraktur</b>, <b>Georgian</b>, <b>Greek</b>, <b>Gujarati</b>, <b>Gurmukhi</b>, <b>HanS</b> (Han simplified), <b>HanS_vert</b> (Han simplified, vertical), <b>HanT</b> (Han traditional), <b>HanT_vert</b> (Han traditional, vertical), <b>Hangul</b>, <b>Hangul_vert</b> (Hangul vertical), <b>Hebrew</b>, <b>Japanese</b>, <b>Japanese_vert</b> (Japanese vertical), <b>Kannada</b>, <b>Khmer</b>, <b>Lao</b>, <b>Latin</b>, <b>Malayalam</b>, <b>Myanmar</b>, <b>Oriya</b> (Odia), <b>Sinhala</b>, <b>Syriac</b>, <b>Tamil</b>, <b>Telugu</b>, <b>Thaana</b>, <b>Thai</b>, <b>Tibetan</b>, <b>Vietnamese</b>.</p>
<p>The same languages and scripts are available from <b>https://github.com/tesseract-ocr/tessdata_best</b>. tessdata_best provides slow language and script models. These models are needed for training. They also can give better OCR results, but the recognition takes much more time.</p>
<p>Both tessdata_fast and tessdata_best only support the LSTM OCR engine.</p>
<p>There is a third repository, <b>https://github.com/tesseract-ocr/tessdata</b>, with models which support both the Tesseract 3 legacy OCR engine and the Tesseract 4 LSTM OCR engine.</p> <h2>CONFIG FILES AND AUGMENTING WITH USER DATA</h2>
<p>Tesseract config files consist of lines with parameter-value pairs (space separated). The parameters are documented as flags in the source code like the following one in tesseractclass.h:</p>
<p>STRING_VAR_H(tessedit_char_blacklist, &quot;&quot;, &quot;Blacklist of chars not to recognize&quot;);</p>
<p>These parameters may enable or disable various features of the engine, and may cause it to load (or not load) various data. For instance, let’s suppose you want to OCR in English, but suppress the normal dictionary and load an alternative word list and an alternative list of patterns — these two files are the most commonly used extra data files.</p>
<p>If your language pack is in <i>/path/to/eng.traineddata</i> and the hocr config is in <i>/path/to/configs/hocr</i> then create three new files:</p>
<p><i>/path/to/eng.user-words</i>:</p>
 <pre>the
quick
brown
fox
jumped</pre> <p><i>/path/to/eng.user-patterns</i>:</p>
 <pre>1-\d\d\d-GOOG-411
www.\n\\\*.com</pre> <p><i>/path/to/configs/bazaar</i>:</p>
 <pre>load_system_dawg     F
load_freq_dawg       F
user_words_suffix    user-words
user_patterns_suffix user-patterns</pre> <p>Now, if you pass the word <i>bazaar</i> as a <i>CONFIGFILE</i> to Tesseract, Tesseract will not bother loading the system dictionary nor the dictionary of frequent words and will load and use the <i>eng.user-words</i> and <i>eng.user-patterns</i> files you provided. The former is a simple word list, one per line. The format of the latter is documented in <i>dict/trie.h</i> on <i>read_pattern_list()</i>.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>TESSDATA_PREFIX</b></p>
<p>If the TESSDATA_PREFIX is set to a path, then that path is used to find the tessdata directory with language and script recognition models and config files. Using <b>--tessdata-dir</b> <i>PATH</i> is the recommended alternative.</p>
<p><b>OMP_THREAD_LIMIT</b></p>
<p>If the tesseract executable was built with multithreading support, it will normally use four CPU cores for the OCR process. While this can be faster for a single image, it gives bad performance if the host computer provides less than four CPU cores or if OCR is made for many images. Only a single CPU core is used with OMP_THREAD_LIMIT=1.</p> <h2>HISTORY</h2>
<p>The engine was developed at Hewlett Packard Laboratories Bristol and at Hewlett Packard Co, Greeley Colorado between 1985 and 1994, with some more changes made in 1996 to port to Windows, and some C++izing in 1998. A lot of the code was written in C, and then some more was written in C++. The C++ code makes heavy use of a list system using macros. This predates STL, was portable before STL, and is more efficient than STL lists, but has the big negative that if you do get a segmentation violation, it is hard to debug.</p>
<p>Version 2.00 brought Unicode (UTF-8) support, six languages, and the ability to train Tesseract.</p>
<p>Tesseract was included in UNLV’s Fourth Annual Test of OCR Accuracy. See <b>https://github.com/tesseract-ocr/docs/blob/main/AT-1995.pdf</b>. Since Tesseract 2.00, scripts are now included to allow anyone to reproduce some of these tests. See <b>https://tesseract-ocr.github.io/tessdoc/TestingTesseract.html</b> for more details.</p>
<p>Tesseract 3.00 added a number of new languages, including Chinese, Japanese, and Korean. It also introduced a new, single-file based system of managing language data.</p>
<p>Tesseract 3.02 added BiDirectional text support, the ability to recognize multiple languages in a single image, and improved layout analysis.</p>
<p>Tesseract 4 adds a new neural net (LSTM) based OCR engine which is focused on line recognition, but also still supports the legacy Tesseract OCR engine of Tesseract 3 which works by recognizing character patterns. Compatibility with Tesseract 3 is enabled by --oem 0. This also needs traineddata files which support the legacy engine, for example those from the tessdata repository (<b>https://github.com/tesseract-ocr/tessdata</b>).</p>
<p>For further details, see the release notes in the Tesseract documentation (<b>https://tesseract-ocr.github.io/tessdoc/ReleaseNotes.html</b>).</p> <h2>RESOURCES</h2>
<p>Main web site: <b>https://github.com/tesseract-ocr</b> User forum: <b>https://groups.google.com/g/tesseract-ocr</b> Documentation: <b>https://tesseract-ocr.github.io/</b> Information on training: <b>https://tesseract-ocr.github.io/tessdoc/Training-Tesseract.html</b></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ambiguous_words/">ambiguous_words</a>(1), <a href="/docs/linux/man/1-cntraining/">cntraining</a>(1), <a href="/docs/linux/man/1-combine_tessdata/">combine_tessdata</a>(1), <a href="/docs/linux/man/1-dawg2wordlist/">dawg2wordlist</a>(1), shape_training(1), <a href="/docs/linux/man/1-mftraining/">mftraining</a>(1), <a href="/docs/linux/man/5-unicharambigs/">unicharambigs</a>(5), <a href="/docs/linux/man/5-unicharset/">unicharset</a>(5), <a href="/docs/linux/man/1-unicharset_extractor/">unicharset_extractor</a>(1), <a href="/docs/linux/man/1-wordlist2dawg/">wordlist2dawg</a>(1)</p> <h2>AUTHOR</h2>
<p>Tesseract development was led at Hewlett-Packard and Google by Ray Smith. The development team has included:</p>
<p>Ahmad Abdulkader, Chris Newton, Dan Johnson, Dar-Shyang Lee, David Eger, Eric Wiseblatt, Faisal Shafait, Hiroshi Takenaka, Joe Liu, Joern Wanke, Mark Seaman, Mickey Namiki, Nicholas Beato, Oded Fuhrmann, Phil Cheatle, Pingping Xiu, Pong Eksombatchai (Chantat), Ranjith Unnikrishnan, Raquel Romano, Ray Smith, Rika Antonova, Robert Moss, Samuel Charron, Sheelagh Lloyd, Shobhit Saxena, and Thomas Kielbus.</p>
<p>For a list of contributors see <b>https://github.com/tesseract-ocr/tesseract/blob/main/AUTHORS</b>.</p> <h2>COPYING</h2>
<p>Licensed under the Apache License, Version 2.0</p>
