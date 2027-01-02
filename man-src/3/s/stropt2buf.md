---
title: "stropt2buf(3)"
name: "stropt2buf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stropt2buf/"
description: "stropt, stroptx, stropt2buf, stropt2str – Parse options from a string (it supports quotation, option arguments)"
---

<p>stropt, stroptx, stropt2buf, stropt2str – Parse options from a string (it supports quotation, option arguments)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stropt.h&gt;
int stropt(const char *input, char **tags, char **args, char *buf);
int stroptx(const char *input, char *features, char *sep, int flags, char **tags, char **args, char *buf);
char *stropt2buf(void *buf, size_t size, char **tags, char **args, char sep, char eq);
char *stropt2str(char **tags, char **args, char sep, char eq);</code></pre><h2>DESCRIPTION</h2>
<p>This small library parses a list of options from a string. Options can be separated by spaces, commas, semicolons, tabs or new line. (e.g. <i>uppercase,bold,underlined</i> ). Options may have arguments (e.g. <i>ro,noatime,uid=0,gid=0</i> ). It is possible to protect symbols and spaces using quote, double quote and backslash (e.g. <i>values='1,2,3,4',equal==</i> )</p>
<dl> 
<dt><b>stropt</b></dt> 
<dd>This function parses a list of options from the string <i>input</i>. Options can be separated by commas, semicolons, tabs oe new lines. Options may have arguments in the form <i>keyword=value</i>. <i>buf</i> is a temporary buffer, it must have the same size of the <i>input</i> string (including the NULL terminator). <i>tags</i> and <i>args</i> are the resulting arrays of options and arguments respectively. Both <i>tags</i> and <i>args</i> have one NULL terminator element at the end. When an option has not an argument the corresponding <i>args</i> element is NULL. For example if <i>input</i> is &quot;font=12,typeface=bodoni,italic&quot;, <i>tags[0]</i>=&quot;font&quot;, <i>tags[1]</i>=&quot;typeface&quot;, <i>tags[2]</i>=&quot;italic&quot;, <i>tags[4]</i>=NULL, <i>args[0]</i>=&quot;12&quot;, <i>args[1]</i>=&quot;bodoni&quot;, <i>args[0]</i>=NULL, <i>args[4]</i>=NULL.</dd>
<dd>When <b>stropt</b> is called with <i>tags</i>, <i>args</i>, and <i>buf</i> all NULL, it parses the input, counting the options. The return value can be used to allocate suitable arrays for <i>tags</i> and <i>args</i>.</dd> 
 
<dd>It is possible to use the same variable as <i>input</i> and <i>buffer</i>. In this case the original value of <i>input</i> is overwritten.</dd></dl>
<dl> 
<dt><b>stroptx</b></dt> 
<dd>This is a more configurable extension of <b>stropt</b>. Arguments having the same names as in <b>stropt</b> have the same meaning as explained above.</dd>
<dd>The string <i>features</i> permits one to enable/disable some of the standard features. Each feature corresponds to a mnemonic character, when the character is in the <i>features</i> string the feature is enabled:</dd> 
 
<dd><b>'</b>: single quoting,</dd> 
 
<dd><b>&quot;</b>: double quoting,</dd> 
 
<dd><b>\</b>: character escape,</dd> 
 
<dd><b>\n</b>:input in several lines,</dd> 
 
<dd><b>=</b>: allow arguments,</dd> 
 
<dd><b>#</b>: support comments.</dd> 
 
<dd>If <i>features</i> is NULL all the features are enabled, when <i>features</i> is an empty string all features are disabled.</dd> 
 
<dd>All the characters included in <i>sep</i> are considered as option separators. If <i>sep</i> is NULL, the default value is &quot; \t;,&quot;.</dd> 
 
<dd>The <i>flag</i> argument may include the bitwise OR of any of the following flag values:</dd> 
 
<dd><b>STROPTX_KEEP_QUOTATION_MARKS_IN_TAGS</b>: preserve the quotation marks in tags,</dd> 
 
<dd><b>STROPTX_KEEP_QUOTATION_MARKS_IN_ARGS</b>: preserve the quotation marks in args,</dd> 
 
<dd><b>STROPTX_KEEP_QUOTATION_MARKS</b>: shortcut for <b>STROPTX_KEEP_QUOTATION_MARKS_IN_TAGS | STROPTX_KEEP_QUOTATION_MARKS_IN_ARGS</b></dd> 
 
<dd><b>STROPTX_ALLOW_MULTIPLE_SEP</b>: when it is not set, a sequence of separators is processed as a single separator, when it is set each sequence of two separators means an empty field in between.</dd> 
 
<dd><b>STROPTX_NEWLINE_TAGS</b>: when set each new line is encoded as a tag &quot;\n&quot;.</dd></dl>
<dl> 
<dt><b>stropt2buf</b></dt> 
<dd>This function re-encodes an array of options (and an array of arguments) in a string. It is the inverse function of of <b>stropt</b>. Given a buffer <i>buf</i> of size <i>size</i>, the array of options <i>tags</i> with their corresponding values in the array <i>args</i> is encoded using the separator character <i>sep</i> and the assignment character <i>eq</i>.</dd>
<dd>Elements whose option tag (element of <i>tags</i>) value is <b>STROPTX_DELETED_TAG</b> are omitted in output.</dd></dl>
<dl> 
<dt><b>stropt2str</b></dt> 
<dd>This is the sibling function of <b>stropt2buf</b>. It uses dynamically allocated memory instead of a buffer provided by the caller. The resulting string must be deallocated using <a href="/docs/linux/man/3-free/">free</a>(3).</dd>
</dl> <h2>RETURN VALUE</h2>
<ul> <li><b>stropt</b> and <b>stroptx</b> return the number of options + 1.</li> <li><b>stropt2buf</b> and <b>stropt2str</b> return the resulting string.</li>
</ul>
<dl> 
 

</dl> <h2>EXAMPLES</h2>
<p>The following function lists the option tags and arguments (without modyfying the input string).</p>
<dl> 
 
<dd> <pre>void parse_args(char *input) {
  int tagc = stropt(input, NULL, NULL, NULL);
  if(tagc &gt; 0) {
    char buf[strlen(input)+1];
    char *tags[tagc];
    char *args[tagc];
    stropt(input, tags, args, buf);
    for (int i=0; i&lt;tagc; i++)
      printf(&quot;%s = %s\n&quot;,tags[i], args[i]);
  }
}</pre> </dd> 
 

</dl>
<p>it is possible to use the same input string as the buffer for parsing (the value of the input string gets lost in this way).</p>
<dl> 
 
<dd> <pre>void parse_args(char *input) {
  int tagc = stropt(input, NULL, NULL, NULL);
  if(tagc &gt; 0) {
    char *tags[tagc];
    char *args[tagc];
    stropt(input, tags, args, input);
    for (int i=0; i&lt;tagc; i++)
      printf(&quot;%s = %s\n&quot;,tags[i], args[i]);
  }
}</pre> </dd> 
 

</dl>
<p>when options to parse have no arguments, args can be set to NULL.</p>
<dl> 
 
<dd> <pre>void parse_args(char *input) {
  int tagc = stropt(input, NULL, NULL, NULL);
  if(tagc &gt; 0) {
    char buf[strlen(input)+1];
    char *tags[tagc];
    stropt(input, tags, NULL, buf);
    for (int i=0; i&lt;tagc; i++)
      printf(&quot;%s \n&quot;,tags[i]);
  }
}</pre> </dd> 
 

</dl>
<p>The following complete program parses and re-encode a string of comma separated arguments deleting those which begin by an uppercase letter.</p>
<dl> 
 
<dd> <pre>#include &lt;stdio.h&gt;
#include &lt;ctype.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;stropt.h&gt;
char *delete_uppercase_options(const char *input) {
  int tagc = stroptx(input, &quot;&quot;, &quot;,&quot;,STROPTX_ALLOW_MULTIPLE_SEP, NULL, NULL, NULL);
  if(tagc &gt; 0) {
    char buf[strlen(input)+1];
    char *tags[tagc];
    int i;
    stroptx(input, &quot;&quot;, &quot;,&quot;,STROPTX_ALLOW_MULTIPLE_SEP, tags, NULL, buf);
    for (i = 0; i &lt; tagc; i++)
      if (tags[i] &amp;&amp; isupper(tags[i][0]))
        tags[i] = STROPTX_DELETED_TAG;
    return stropt2str(tags, NULL, ',', '=');
  } else
    return NULL;
}
int main(int argc, char *argv[]) {
  if (argc &gt; 1) {
    char *result = delete_uppercase_options(argv[1]);
    printf(&quot;%s\n&quot;, result);
    free(result);
  }
  return 0;
}</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>VirtualSquare. Project leader: Renzo Davoli.</p>
