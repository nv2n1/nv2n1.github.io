---
title: "bt_split_names(3)"
name: "bt_split_names"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bt_split_names/"
description: "bt_split_names – splitting up BibTeX names and lists of names"
---

<p>bt_split_names – splitting up BibTeX names and lists of names</p> <h2>SYNOPSIS</h2>
<pre><code>   bt_stringlist * bt_split_list (char *   string,
                                  char *   delim,
                                  char *   filename,
                                  int      line,
                                  char *   description);
   void bt_free_list (bt_stringlist *list);
   bt_name * bt_split_name (char *  name,
                            char *  filename, 
                            int     line,
                            int     name_num);
   void bt_free_name (bt_name * name);</code></pre><h2>DESCRIPTION</h2>
<p>When BibTeX files are used for their original purpose---bibliographic entries describing scholarly publications---processing lists of names (authors and editors mostly) becomes important. Although such name-processing is outside the general-purpose database domain of most of the <b>btparse</b> library, these splitting functions are provided as a concession to reality: most BibTeX data files use the BibTeX conventions for author names, and a library to process that data ought to be capable of processing the names.</p>
<p>Name-processing comes in two stages: first, split up a list of names into individual strings; second, split up each name into &quot;parts&quot; (first, von, last, and jr). The first is actually quite general: you could pick a delimiter (such as 'and', used for lists of names) and use it to divide any string into substrings. bt_split_list() could then be called to break up the original string and extract the substrings. bt_split_name(), however, is quite specific to four-part author names written using BibTeX conventions. (These conventions are described informally in any BibTeX documentation; the description you will find here is more formal and algorithmic---and thus harder to understand.)</p>
<p>See bt_format_names for information on turning split-up names back into strings in a variety of ways.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>bt_split_list()</b></dt> 
<dd> <pre>   bt_stringlist * bt_split_list (char *   string,
                                  char *   delim,
                                  char *   filename,
                                  int      line,
                                  char *   description)
    </pre> <p>Splits &quot;string&quot; into substrings delimited by &quot;delim&quot; (a fixed string). The splitting is done according to the rules used by BibTeX for splitting up a list of names, in particular:</p> </dd>
</dl> <ul> <li>delimiters at beginning or end of string are ignored</li> <li>delimiters must be surrounded by whitespace</li> <li>matching of delimiters is case insensitive</li> <li>delimiters at non-zero brace depth are ignored</li>
</ul> <p>For instance, if the delimiter is &quot;and&quot;, then the string</p>

<pre>   Candy and Apples AnD {Green Eggs and Ham}
</pre>
<p>splits into three substrings: &quot;Candy&quot;, &quot;Apples&quot;, and &quot;{Green Eggs and Ham}&quot;.</p>
<p>If there are extra delimiters at the extremities of the string---say, an &quot;and&quot; at the beginning of the string---then they are included in the first/last string; no warning is currently printed, but this may change. Successive delimiters (&quot;and and&quot;) result in a warning and a NULL string being added to the list of substrings. For instance, the string</p>

<pre>   and Joe Q. Blow and and Smith, Jr., John
</pre>
<p>would split into three substrings: &quot;and Joe Q. Blow&quot;, &quot;NULL&quot;, and &quot;Smith, Jr., John&quot;.</p>
<p>(If these rules seem somewhat odd, don't blame me: I just implemented BibTeX's observed behaviour and added warning messages for one of the more obvious and easily-detected mistakes.)</p>
<p>The substrings are returned as a &quot;bt_stringlist&quot; structure:</p>

<pre>   typedef struct
   {
      char *  string;
      int     num_items;
      char ** items;
   } bt_stringlist;
</pre>
<p>There is currently no elegant interface to this structure: you just have to poke around in it yourself. The fields are:</p>
<dl> 
<dt>&quot;string&quot;</dt> 
<dd>a copy of the &quot;string&quot; parameter passed to bt_split_list(), but with NUL characters replacing the space after each substring. (This is safe because delimiters must be surrounded by whitespace, which means that each substring is followed by whitespace which is not part of the substring.) You probably shouldn't fiddle with &quot;string&quot;; it's just there so that bt_free_list() has something to free().</dd> 
<dt>&quot;num_items&quot;</dt> 
<dd>the number of substrings found in the string passed to bt_split_list().</dd> 
<dt>&quot;items&quot;</dt> 
<dd>an array of &quot;num_items&quot; pointers into &quot;string&quot;. For instance, &quot;items[1]&quot; points to the second substring. Since &quot;string&quot; has been mangled with NUL characters, it is safe to treat &quot;items[i]&quot; as a regular C string. <p>&quot;filename&quot;, &quot;line&quot;, and &quot;description&quot; are all used for generating warning messages. &quot;filename&quot; and &quot;line&quot; simply describe where the string came from, and &quot;description&quot; is a brief (one word) description of the substrings. For instance, if you are splitting a list of names, supply &quot;name&quot; for &quot;description&quot;---that way, warnings will refer to &quot;name X&quot; rather than &quot;substring x&quot;.</p> </dd>
</dl> 
<dl> 
<dt><b>bt_free_list()</b></dt> 
<dd> <pre>   void bt_free_list (bt_stringlist *list)
    </pre> <p>Frees a &quot;bt_stringlist&quot; structure as returned by bt_split_list(). That is, it frees the copy of the string you passed to bt_split_list(), and then frees the structure itself.</p> </dd> 
<dt><b>bt_split_name()</b></dt> 
<dd> <pre>   bt_name * bt_split_name (char *  name,
                            char *  filename, 
                            int     line,
                            int     name_num)
    </pre> <p>Splits a single BibTeX-style author name into four parts: first, von, last, and jr. This can handle almost all names in the style of the major Western European languages, but not quite. (Alas!)</p> <p>A name is split by first dividing into tokens; tokens are separated by whitespace or commas at brace-level zero. Thus the name</p>  <pre>   van der Graaf, Horace Q.
    </pre> <p>has five tokens, whereas the name</p>  <pre>   {Foo, Bar, and Sons}
    </pre> <p>consists of a single token.</p> <p>How tokens are divided into parts depends on the form of the name. If the name has no commas at brace-level zero (as in the second example), then it is assumed to be in either &quot;first last&quot; or &quot;first von last&quot; form. If there are no tokens that start with a lower-case letter, then &quot;first last&quot; form is assumed: the final token is the last name, and all other tokens form the first name. Otherwise, the earliest contiguous sequence of tokens with initial lower-case letters is taken as the `von' part; if this sequence includes the final token, then a warning is printed and the final token is forced to be the `last' part.</p> <p>If a name has a single comma, then it is assumed to be in &quot;von last, first&quot; form. A leading sequence of tokens with initial lower-case letters, if any, forms the `von' part; tokens between the `von' and the comma form the `last' part; tokens following the comma form the `first' part. Again, if there are no token following a leading sequence of lowercase tokens, a warning is printed and the token immediately preceding the comma is taken to be the `last' part.</p> <p>If a name has more than two commas, a warning is printed and the name is treated as though only the first two commas were present.</p> <p>Finally, if a name has two commas, it is assumed to be in &quot;von last, jr, first&quot; form. (This is the only way to represent a name with a `jr' part.) The parsing of the name is the same as for a one-comma name, except that tokens between the two commas are taken to be the `jr' part.</p> <p>The one case not properly handled by BibTeX name conventions is a name with a 'jr' part not separated from the last name by a comma; for example:</p>  <pre>   Henry Ford Jr.
   George Herbert Walker Bush III
    </pre> <p>Both of these would be incorrectly interpreted by both BibTeX and <b>bt_split_name()</b>: the &quot;Jr.&quot; or &quot;III&quot; token would be taken as the last name, and the other tokekens as a two- or four-part first name. The workaround is to shoehorn the 'jr' into the last name:</p>  <pre>   Henry {Ford Jr.}
   George Herbert Walker {Bush III}
    </pre> <p>but this will make it impossible to extract the last name on its own, e.g. to generate &quot;author-year&quot; style citations. This design flaw may be fixed in a future version of <b>btparse</b>.</p> <p>The split-up name is returned as a &quot;bt_name&quot; structure:</p>  <pre>   typedef struct
   {
      bt_stringlist * tokens;
      char ** parts[BT_MAX_NAMEPARTS];
      int     part_len[BT_MAX_NAMEPARTS];
   } bt_name;
    </pre> <p>Again, there's no nice interface to this structure; you'll just have to access the fields individually. They are:</p> </dd>
</dl> <dl> 
<dt>&quot;tokens&quot;</dt> 
<dd>the name, broken down into a flat list of tokens. See above for a description of the &quot;bt_stringlist&quot; structure.</dd> 
<dt>&quot;parts&quot;</dt> 
<dd>an array of arrays of pointers into the token list. The major dimension of this beast is the &quot;name part;&quot; you should index this dimension using the &quot;bt_namepart&quot; enum. For instance, &quot;parts[BTN_LAST]&quot; is an array of pointers to the tokens comprising the last name; &quot;parts[BTN_LAST][1]&quot; is a &quot;char *&quot;: the second token of the 'last' part; and &quot;parts[BTN_LAST][1][0]&quot; is the first character of the second token of the 'last' part.</dd> 
<dt>&quot;part_len&quot;</dt> 
<dd>the length, in tokens, of each part. For instance, you might loop over all tokens in the 'first' part as follows (assuming &quot;name&quot; is a &quot;bt_name *&quot; returned by bt_split_name()):  <pre>   for (i = 0; i &lt; name-&gt;part_len[BTN_FIRST]; i++)
   {
      printf (&quot;token %d of first name: %s\n&quot;,
              i, name-&gt;parts[BTN_FIRST][i]);
   }
    </pre> </dd>
</dl> 
<dl> 
<dt><b>bt_free_name()</b></dt> 
<dd> <pre>   void bt_free_name (bt_name * name)
    </pre> <p>Frees the &quot;bt_name&quot; structure created by bt_split_name() (including the &quot;bt_stringlist&quot; structure inside the &quot;bt_name&quot;).</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>btparse, bt_format_names</p> <h2>AUTHOR</h2>
<p>Greg Ward &lt;gward@python.net&gt;</p>
