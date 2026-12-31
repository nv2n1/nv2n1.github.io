---

title: "hspell(3)"
name: "hspell"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hspell/"
description: "hspell – Hebrew spellchecker (C API)"
---

<p>hspell – Hebrew spellchecker (C API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hspell.h&gt;
int hspell_init(struct dict_radix **dictp, int flags);
void hspell_uninit(struct dict_radix *dictp);
int hspell_check_word(struct dict_radix *dict, const char *word, int *preflen);
void hspell_trycorrect(struct dict_radix *dict, const char *word, struct corlist *cl);
int corlist_init(struct corlist *cl);
int corlist_free(struct corlist *cl);
int corlist_n(struct corlist *cl);
char *corlist_str(struct corlist *cl, int i);
unsigned int hspell_is_canonic_gimatria(const char *word);
typedef int hspell_word_split_callback_func(const char *word, const char *baseword, int preflen, int prefspec);
int hspell_enum_splits(struct dict_radix *dict, const char *word, hspell_word_split_callback_func *enumf);
void hspell_set_dictionary_path(const char *path);
const char *hspell_get_dictionary_path(void);</code></pre><h2>DESCRIPTION</h2>
<p>This manual describes the C API of the Hspell Hebrew spellchecker. Please refer to <b><a href="/docs/linux/man/1-hspell/">hspell</a></b>(1) for a description of the Hspell project, its spelling standard, and how it works.</p>
<p>The <b>hspell_init()</b> function must be called first to initialize the Hspell library. It sets up some global structures (see CAVEATS section) and then reads the necessary dictionary files (whose places are fixed when the library is built). The <i>'dictp'</i> parameter is a pointer to a <i>struct dict_radix*</i> object, which is modified to point to a newly allocated dictionary. A typical <b>hspell_init()</b> call therefore looks like</p>
<p> <br/> struct dict_radix *dict; <br/> hspell_init(&amp;dict, flags);</p>
<p>Note that the (struct dict_radix*) type is an opaque pointer - the library user has no access to the separate fields in this structure.</p>
<p>The <i>'flags'</i> parameter can contain a bitwise or'ing of several flags that modify Hspell's default behavior; Turning on HSPELL_OPT_HE_SHEELA allows Hspell to recognize the interrogative He prefix (he ha-she'ela). HSPELL_OPT_DEFAULT is a synonym for turning on no special flag, i.e., it evaluates to 0.</p>
<p><b>hspell_init()</b> returns 0 on success, or negative numbers on errors. Currently, the only error is -1, meaning the dictionary files could not be read.</p>
<p>The <b>hspell_uninit()</b> function undoes the effects of <b>hspell_init()</b>, freeing any memory that was allocated during initialization.</p>
<p>The <b>hspell_check_word()</b> function checks whether a certain word is a correct Hebrew word (possibly with prefix particles attached in a syntacticly-correct manner). 1 is returned if the word is correct, or 0 if it is incorrect.</p>
<p>The <i>'word'</i> parameter should be a single Hebrew word, in the iso8859-8 encoding, possibly containing the ASCII quote or double-quote characters (signifying the geresh and gershayim used in Hebrew for abbreviations, acronyms, and a few foreign sounds). If the calling programs works with other encodings, it must convert the word to iso8859-8 first. In particular cp1255 (the MS-Windows Hebrew encoding) extensions to iso8859-8 like niqqud characters, geresh or gershayim, are currently not recognized and must be removed from the word prior to calling <b>hspell_check_word()</b>.</p>
<p>Into the <i>'preflen'</i> parameter, the function writes back the number of characters it recognized as a prefix particle - the rest of the 'word' is a stand-alone word. Because Hebrew words typically can be read in several different ways, this feature (of getting just one prefix from one possible reading) is usually not very useful, and it is likely to be removed in a future version.</p>
<p>The <b>hspell_enum_splits()</b> function provides a way to get all possible splitting of the given <i>'word'</i> into an optional prefix particle and a stand-alone word. For each possible (and legal, as some words cannot accept certain prefixes) split, a user-defined callback function is called. This callback function is given the whole word, the length of the prefix, the stand-alone word, and a bitfield which describes what types of words this prefix can get. Note that in some cases, a word beginning with the letter waw gets this waw doubled before a prefix, so sometimes strlen(word)!=strlen(baseword)+preflen.</p>
<p>The <b>hspell_trycorrect()</b> tries to find a list of possible corrections for an incorrect word. Because in Hebrew the word density is high (a random string of letters, especially if short, has a high probability of being a correct word), this function attempts to try corrections based on the assumption of a spelling error (replacement of letters that sound alike, missing or spurious immot qri'a), not typo (slipped finger on the keyboard, etc.) - see also CAVEATS.</p>
<p><b>hspell_trycorrect()</b> returns the correction list into a structure of type <i>struct corlist</i>. This structure must be first allocated with a call to <b>corlist_init()</b> and subsequently freed with <b>corlist_free()</b>. The <b>corlist_n()</b> macro returns the number of words held in an allocated corlist, and <b>corlist_str()</b> returns the i'th word. Accordingly, here is an example usage of <b>hspell_trycorrect()</b>:</p>
<p> <br/> struct corlist cl; <br/> printf (&quot;Found misspelled word %s. Possible corrections:\n&quot;, w); <br/> corlist_init (&amp;cl); <br/> hspell_trycorrect (dict, w, &amp;cl); <br/> for (i=0; i&lt;corlist_n(&amp;cl); i++) { <br/> printf (&quot;%s\n&quot;, corlist_str(&amp;cl, i)); <br/> }</p>
<p>The <b>hspell_is_canonic_gimatria()</b> function checks whether the given word is a <i>canonic</i> gimatria - i.e., the proper way to write in gimatria the number it represents. The caller might want to accept canonic gimatria as proper Hebrew words, even if <b>hspell_check_word()</b> previously reported such word to be a non-existent word. <b>hspell_is_canonic_gimatria()</b> returns the number represented as gimatria in 'word' if it is indeed proper gimatria (in canonic form), or 0 otherwise.</p>
<p><b>hspell_init()</b> normally reads the dictionary files from a path compiled into the library. This makes sense when the library's code and the dictionaries are distributed together, but in some scenarios the library user might want to use the Hspell dictionaries that are already present on the system in an arbitrary path. The function <b>hspell_set_dictionary_path()</b> can be used to set this path, and should be used before calling <b>hspell_init()</b>. The given path is that of the word list, and other input files have that path with an appended prefix. <b>hspell_get_dictionary_path()</b> can be used to find the current path. On many installations, this defaults to &quot;/usr/local/share/hspell/hebrew.wgz&quot;.</p>
 <h2>LINKING</h2>
<p>On most systems, the Hspell library is compiled to use the Zlib library for reading the compressed dictionaries. Therefore, a program linking with the Hspell library must also be linked with the Zlib library (usually, by adding &quot;-lz&quot; to the compilation line).</p>
<p>Programs that use <i>autoconf</i> to search for the Hspell library, should remember to tell AC_CHECK_LIB to also link with the -lz library when checking for -lhspell.</p>
 <h2>CAVEATS</h2>
<p>While the API described here has been stable for years, it may change in the future. Users are encouraged to compare the values of the integer macros <b>HSPELL_VERSION_MAJOR</b> and <b>HSPELL_VERSION_MINOR</b> to those expected by the writer of the program. A third macro, <b>HSPELL_VERSION_EXTRA</b> contains a string which can describe subrelease modifications (e.g., beta versions).</p>
<p>The current Hspell C API is very low-level, in the sense that it leaves the user to implement many features that some users take for granted that a spell-checker should provide. For example it doesn't provide any facilities for a user-defined personal dictionary. It also has separate functions for checking valid Hebrew words and valid gimatria, and no function to do both. It is assumed that the caller - a bigger spell-checking library or word processor (for example), will already have these facilities. If not, you may wish to look at the sources of <b><a href="/docs/linux/man/1-hspell/">hspell</a></b>(1) for an example implementation.</p>
<p>Currently there is no concept of separate Hspell &quot;contexts&quot; in an application. Some of the context is now global for the entire application: currently, a single list of legal prefix-particles is kept, and the dictionary read by <b>hspell_init()</b> is always read from the global default place. This may be solved in a later version, e.g., by switching to an API like:</p>
<p> <br/> context = hspell_new_context(); <br/> hspell_set_dictionary_path(context, &quot;/some/path/hebrew.wgz&quot;); <br/> hspell_init(context, flags); <br/> ... <br/> hspell_check_word(context, word, preflenp);</p>
<p>Note that despite the global context mentioned above, after initialization all functions described here are <i>thread-safe</i>, because they only read the dictionary data, not write to it.</p>
<p><b>hspell_trycorrect()</b> is not as powerful as it could have been, with typos or certain kinds of spelling mistakes not giving useful correction suggestions. Along with more types of corrections, <b>hspell_trycorrect()</b> needs a better way to order the likelihood of the corrections, as an unordered list of 100 corrections would be just as useful (or rather, useless) as none.</p>
<p>In some cases of errors during <b>hspell_init()</b>, warning messages are printed to the standard errors. This is a bad thing for a library to do.</p>
<p>There are too many CAVEATS in this manual.</p>
 <h2>VERSION</h2>
<p>The version of <b>hspell</b> described by this manual page is 1.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2017, Nadav Har'El &lt;nyh@math.technion.ac.il&gt; and Dan Kenigsberg &lt;danken@cs.technion.ac.il&gt;.</p>
<p>Hspell is free software, released under the GNU Affero General Public License (AGPL) version 3. Note that not only the programs in the distribution, but also the dictionary files and the generated word lists, are licensed under the AGPL. There is no warranty of any kind.</p>
<p>See the LICENSE file for more information and the exact license terms.</p>
<p>The latest version of this software can be found in <b>http://hspell.ivrix.org.il/</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-hspell/">hspell</a></b>(1)</p>
