---

title: "hunspell(3)"
name: "hunspell"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hunspell/"
description: "hunspell – spell checking, stemming, morphological generation and analysis"
---

<p><b>hunspell</b> - spell checking, stemming, morphological generation and analysis</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hunspell.hxx&gt; /* or */
#include &lt;hunspell.h&gt;
Hunspell(const char *affpath, const char *dpath);
Hunspell(const char *affpath, const char *dpath, const char * key);
~Hunspell();
int add_dic(const char *dpath);
int add_dic(const char *dpath, const char *key);
int spell(const char *word);
int spell(const char *word, int *info, char **root);
int suggest(char***slst, const char *word);
int analyze(char***slst, const char *word);
int stem(char***slst, const char *word);
int stem(char***slst, char **morph, int n);
int generate(char***slst, const char *word, const char *word2);
int generate(char***slst, const char *word, char **desc, int n);
void free_list(char ***slst, int n);
int add(const char *word);
int add_with_affix(const char *word, const char *example);
int remove(const char *word);
char * get_dic_encoding();
const char * get_wordchars();
const std::vector&lt;w_char&gt;&amp; get_wordchars_utf16();
struct cs_info * get_csconv();
const char * get_version();</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Hunspell</b> library routines give the user word-level linguistic functions: spell checking and correction, stemming, morphological generation and analysis in item-and-arrangement style.</p>
<p>The optional C header contains the C interface of the C++ library with Hunspell_create and Hunspell_destroy constructor and destructor, and an extra HunHandle parameter (the allocated object) in the wrapper functions (see in the C header file <b>hunspell.h</b>).</p>
<p>The basic spelling functions, <b>spell()</b> and <b>suggest()</b>, can also be used for stemming, morphological generation and analysis via XML input (see XML API).</p> <h3>Constructor and destructor</h3>
<p>Hunspell's constructor takes the paths to the affix and dictionary files. (On Windows, use UTF-8 encoded paths starting with the long path prefix \\?\ to handle system-independent character encoding and very long path names.) See the <b><a href="/docs/linux/man/4-hunspell/">hunspell</a></b>(4) manual page for the dictionary format. The optional <b>key</b> parameter is for dictionaries encrypted by the <b>hzip</b> tool of the Hunspell distribution.</p> <h3>Extra dictionaries</h3>
<p>The add_dic() function loads an extra dictionary file. The extra dictionaries use the affix file of the allocated Hunspell object. The maximum number of extra dictionaries is limited in the source code (20).</p> <h3>Spelling and correction</h3>
<p>The spell() function returns non-zero, if the input word is recognised by the spell checker, and a zero value if not. Optional reference variables return a bit array (info) and the root word of the input word. Info bits checked with the SPELL_COMPOUND, SPELL_FORBIDDEN or SPELL_WARN macros mark compound words, explicitly forbidden words, and probably bad words. Since version 1.3, the non-zero return value is 2 for dictionary words with the &quot;WARN&quot; flag (probably bad words).</p>
<p>The suggest() function has two input parameters: a reference to the output suggestion list, and an input word. The function returns the number of suggestions. The reference variable will hold the address of the newly allocated suggestion list, or NULL if the return value of suggest() is zero. The maximum number of suggestions is limited in the source code.</p>
<p>The spell() and suggest() can recognize XML input, see the XML API section.</p> <h3>Morphological functions</h3>
<p>The plain stem() and analyze() functions are similar to suggest(), but instead of suggestions they return stems and results of the morphological analysis. The plain generate() takes a second word as well. This extra word and its affixation serve as the model for morphologically generating the requested forms of the first word.</p>
<p>These functions only return useful results for dictionaries whose entries carry morphological description fields (po:, st:, is:, ts:, al:, ds:, dp: etc., as documented in <b>hunspell</b>(5)). Most widely distributed dictionaries (including the en_US, fr, nl and hu_HU dictionaries shipped by Linux distributions and LibreOffice) do not include this metadata, and analyze(), stem() and generate() will return an empty list for them. This is a property of the dictionary, not a bug in the library. See tests/morph.aff and tests/morph.dic in the Hunspell source tree for a minimal dictionary that exercises these functions.</p>
<p>The extended stem() and generate() use the results of a morphological analysis:</p>
 <pre>char ** result, result2;
int n1 = analyze(&amp;result, &quot;words&quot;);
int n2 = stem(&amp;result2, result, n1);   </pre> <p>The morphological annotation of the Hunspell library uses fixed field identifiers (two letters and a colon); see the <b><a href="/docs/linux/man/4-hunspell/">hunspell</a></b>(4) manual page.</p>
 <pre>char ** result;
char * affix = &quot;is:plural&quot;; // description depends from dictionaries, too
int n = generate(&amp;result, &quot;word&quot;, &amp;affix, 1);
for (int i = 0; i &lt; n; i++) printf(&quot;%s\n&quot;, result[i]);</pre> <h3>Memory deallocation</h3>
<p>The free_list() function frees the memory allocated by the suggest(), analyze(), generate() and stem() functions.</p> <h3>Other functions</h3>
<p>The add(), add_with_affix() and remove() are helper functions for implementing a personal dictionary, used to add and remove words from the base dictionary at run time. The add_with_affix() function uses a second root word as the model for the affixation and compounding of the new word.</p>
<p>The get_dic_encoding() function returns &quot;ISO8859-1&quot; or the character encoding defined in the affix file with the &quot;SET&quot; keyword.</p>
<p>The get_csconv() function returns the 8-bit character case table of the encoding of the dictionary.</p>
<p>The get_wordchars() and get_wordchars_utf16() functions return the extra word characters defined for tokenization in the affix file by the &quot;WORDCHARS&quot; keyword.</p>
<p>The get_version() returns the version string of the library.</p> <h3>XML API</h3>
<p>The spell() function returns non-zero for the &quot;&lt;?xml?&gt;&quot; input indicating the XML API support.</p>
<p>The suggest() function stems, analyzes and generates the forms of the input word when called with one of the following &quot;SPELLML&quot; syntaxes:</p>
 <pre>&lt;?xml?&gt;
&lt;query type=&quot;analyze&quot;&gt;
&lt;word&gt;dogs&lt;/word&gt;
&lt;/query&gt;</pre>  <pre>&lt;?xml?&gt;
&lt;query type=&quot;stem&quot;&gt;
&lt;word&gt;dogs&lt;/word&gt;
&lt;/query&gt;</pre>  <pre>&lt;?xml?&gt;
&lt;query type=&quot;generate&quot;&gt;
&lt;word&gt;dog&lt;/word&gt;
&lt;word&gt;cats&lt;/word&gt;
&lt;/query&gt;</pre>  <pre>&lt;?xml?&gt;
&lt;query type=&quot;generate&quot;&gt;
&lt;word&gt;dog&lt;/word&gt;
&lt;code&gt;&lt;a&gt;is:pl&lt;/a&gt;&lt;a&gt;is:poss&lt;/a&gt;&lt;/code&gt;
&lt;/query&gt;</pre>  <pre>&lt;?xml?&gt;
&lt;query type=&quot;add&quot;&gt;
&lt;word&gt;word&lt;/word&gt;
&lt;/query&gt;</pre>  <pre>&lt;?xml?&gt;
&lt;query type=&quot;add&quot;&gt;
&lt;word&gt;word&lt;/word&gt;
&lt;word&gt;model_word_for_affixation_and_compounding&lt;/word&gt;
&lt;/query&gt;</pre> 

<p>The outputs of the type=&quot;stem&quot; query and the stem() library function are the same. The output of the type=&quot;analyze&quot; query is a string containing a &lt;code&gt;&lt;a&gt;result1&lt;/a&gt;&lt;a&gt;result2&lt;/a&gt;...&lt;/code&gt; element. This element can be used in the second syntax of the type=&quot;generate&quot; query.</p> <h2>EXAMPLE</h2>
<p>See analyze.cxx in the Hunspell distribution.</p> <h2>AUTHORS</h2>
<p>Hunspell is based on Ispell's spell checking algorithms and OpenOffice.org's Myspell source code.</p>
<p>Author of International Ispell is Geoff Kuenning.</p>
<p>Author of MySpell is Kevin Hendricks.</p>
<p>Author of Hunspell is László Németh.</p>
<p>Author of the original C API is Caolan McNamara.</p>
<p>Author of the Aspell table-driven phonetic transcription algorithm and code is Björn Jacke.</p>
<p>See also THANKS and Changelog files of Hunspell distribution.</p>
