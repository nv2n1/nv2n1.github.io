---

title: "getsubopt(3)"
name: "getsubopt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getsubopt/"
description: "getsubopt – parse suboption arguments from a string"
---

<p> getsubopt &#8211; parse suboption arguments from a string </p>
<h2>SYNOPSIS</h2>
<p> <code>#include &lt;stdlib.h&gt;</code> </p>
<p> <code>int getsubopt(char **optionp</code><i>, char * const *</i><code>tokens</code><i>, char **</i><code>valuep</code><i>);</i> </p>
<p> Feature Test Macro Requirements for glibc (see <code><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></code>(7)): </p>
<p> <code>getsubopt</code>():</p>
<dl>
<dd> _XOPEN_SOURCE&nbsp;&gt;= 500<br/>
&nbsp;&nbsp;&nbsp;&nbsp;||&nbsp;/*&nbsp;Since glibc 2.12:&nbsp;*/&nbsp;_POSIX_C_SOURCE&nbsp;&gt;=&nbsp;200809L</dd></dl>
<h2>DESCRIPTION</h2>
<p> <code>getsubopt</code>() parses the list of comma-separated suboptions provided in <i>optionp</i>. (Such a suboption list is typically produced when <code><a href="/docs/linux/man/3-getopt/">getopt</a></code>(3) is used to parse a command line; see for example the <i>-o</i> option of <code><a href="/docs/linux/man/8-mount/">mount</a></code>(8).) Each suboption may include an associated value, which is separated from the suboption name by an equal sign. The following is an example of the kind of string that might be passed in <i>optionp</i>: </p>
<p> <code>ro,name=xyz</code> </p>
<p> The <i>tokens</i> argument is a pointer to a NULL-terminated array of pointers to the tokens that <code>getsubopt</code>() will look for in <i>optionp</i>. The tokens should be distinct, null-terminated strings containing at least one character, with no embedded equal signs or commas. </p>
<p> Each call to <code>getsubopt</code>() returns information about the next unprocessed suboption in <i>optionp</i>. The first equal sign in a suboption (if any) is interpreted as a separator between the name and the value of that suboption. The value extends to the next comma, or (for the last suboption) to the end of the string. If the name of the suboption matches a known name from <i>tokens</i>, and a value string was found, <code>getsubopt</code>() sets <i>*valuep</i> to the address of that string. The first comma in <i>optionp</i> is overwritten with a null byte, so <i>*valuep</i> is precisely the &quot;value string&quot; for that suboption. </p>
<p> If the suboption is recognized, but no value string was found, <i>*valuep</i> is set to NULL. </p>
<p> When <code>getsubopt</code>() returns, <i>optionp</i> points to the next suboption, or to the null byte (&#8216;\0&#8217;) at the end of the string if the last suboption was just processed.  </p>
<h2>RETURN VALUE</h2>
<p> If the first suboption in <i>optionp</i> is recognized, <code>getsubopt</code>() returns the index of the matching suboption element in <i>tokens</i>. Otherwise, -1 is returned and <i>*valuep</i> is the entire <i>name</i><code>[=</code><i>value</i><code>]</code> string. </p>
<p> Since <i>*optionp</i> is changed, the first suboption before the call to <code>getsubopt</code>() is not (necessarily) the same as the first suboption after <code>getsubopt</code>().  </p>
<h2>ATTRIBUTES</h2>
<p> For an explanation of the terms used in this section, see <code><a href="/docs/linux/man/7-attributes/">attributes</a></code>(7). </p>
<table BORDER>
<tr VALIGN=top>
<td><code>Interface</code></td>
<td><code>Attribute</code></td>
<td><code>Value</code>
</td>
</tr>
<tr VALIGN=top>
<td> <code>getsubopt</code>() </td>
<td>Thread safety</td>
<td>MT-Safe
</td>
</tr>
</table>
<h2>CONFORMING TO</h2>
<p> POSIX.1-2001, POSIX.1-2008.  </p>
<h2>NOTES</h2>
<p> Since <code>getsubopt</code>() overwrites any commas it finds in the string <i>*optionp</i>, that string must be writable; it cannot be a string constant.  </p>
<h2>EXAMPLES</h2>
<p> The following program expects suboptions following a &quot;-o&quot; option. </p>
<p> #define _XOPEN_SOURCE 500 #include &lt;stdlib.h&gt; #include &lt;assert.h&gt; #include &lt;stdio.h&gt; </p>
<p> int main(int argc, char **argv) { <br/>
&nbsp;&nbsp;&nbsp;&nbsp;enum&nbsp;{ <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;RO_OPT&nbsp;=&nbsp;0, <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;RW_OPT, <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;NAME_OPT <br/>
&nbsp;&nbsp;&nbsp;&nbsp;}; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;char&nbsp;*const token[]&nbsp;=&nbsp;{ <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[RO_OPT]&nbsp;&nbsp;&nbsp;=&nbsp;&quot;ro&quot;, <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[RW_OPT]&nbsp;&nbsp;&nbsp;=&nbsp;&quot;rw&quot;, <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[NAME_OPT]&nbsp;=&nbsp;&quot;name&quot;, <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;NULL <br/>
&nbsp;&nbsp;&nbsp;&nbsp;}; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;char&nbsp;*subopts; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;char&nbsp;*value; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;int opt; </p>
<p> <br/>
&nbsp;&nbsp;&nbsp;&nbsp;int readonly&nbsp;=&nbsp;0; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;int readwrite&nbsp;=&nbsp;0; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;char&nbsp;*name&nbsp;=&nbsp;NULL; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;int errfnd&nbsp;=&nbsp;0; </p>
<p> <br/>
&nbsp;&nbsp;&nbsp;&nbsp;while&nbsp;((opt&nbsp;=&nbsp;getopt(argc, argv,&nbsp;&quot;o:&quot;))&nbsp;!=&nbsp;-1)&nbsp;{ <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;switch&nbsp;(opt)&nbsp;{ <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;case&nbsp;&#8216;o&#8217;: <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;subopts&nbsp;=&nbsp;optarg; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;while&nbsp;(*subopts&nbsp;!=&nbsp;&#8216;\0&#8217;&nbsp;&amp;&amp;&nbsp;!errfnd)&nbsp;{ </p>
<p> <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;switch&nbsp;(getsubopt(&amp;subopts, token,&nbsp;&amp;value))&nbsp;{ <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;case RO_OPT: <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;readonly&nbsp;=&nbsp;1; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;break; </p>
<p> <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;case RW_OPT: <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;readwrite&nbsp;=&nbsp;1; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;break; </p>
<p> <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;case NAME_OPT: <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if&nbsp;(value&nbsp;==&nbsp;NULL)&nbsp;{ <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;fprintf(stderr,&nbsp;&quot;Missing value for&nbsp;&quot; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&quot;suboption&nbsp;&#8216;%s&#8217;\n&quot;, token[NAME_OPT]); <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;errfnd&nbsp;=&nbsp;1; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;continue; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;} </p>
<p> <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;name&nbsp;=&nbsp;value; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;break; </p>
<p> <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;default: <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;fprintf(stderr,&nbsp;&quot;No match found&nbsp;&quot; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&quot;for token:&nbsp;/%s/\n&quot;, value); <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;errfnd&nbsp;=&nbsp;1; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;break; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;} <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;} <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if&nbsp;(readwrite&nbsp;&amp;&amp;&nbsp;readonly)&nbsp;{ <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;fprintf(stderr,&nbsp;&quot;Only one of&nbsp;&#8216;%s&#8217;&nbsp;and&nbsp;&#8216;%s&#8217;&nbsp;can be&nbsp;&quot; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&quot;specified\n&quot;, token[RO_OPT], token[RW_OPT]); <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;errfnd&nbsp;=&nbsp;1; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;} <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;break; </p>
<p> <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;default: <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;errfnd&nbsp;=&nbsp;1; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;} <br/>
&nbsp;&nbsp;&nbsp;&nbsp;} </p>
<p> <br/>
&nbsp;&nbsp;&nbsp;&nbsp;if&nbsp;(errfnd || argc&nbsp;==&nbsp;1)&nbsp;{ <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;fprintf(stderr,&nbsp;&quot;\nUsage:&nbsp;%s -o&nbsp;&lt;suboptstring&gt;\n&quot;, argv[0]); <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;fprintf(stderr,&nbsp;&quot;suboptions are&nbsp;&#8216;ro&#8217;,&nbsp;&#8216;rw&#8217;,&nbsp;&quot; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&quot;and&nbsp;&#8216;name=&lt;value&gt;&#8216;\n&quot;); <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;exit(EXIT_FAILURE); <br/>
&nbsp;&nbsp;&nbsp;&nbsp;} </p>
<p> <br/>
&nbsp;&nbsp;&nbsp;&nbsp;/*&nbsp;Remainder of program...&nbsp;*/ </p>
<p> <br/>
&nbsp;&nbsp;&nbsp;&nbsp;exit(EXIT_SUCCESS); }  </p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/3-getopt/">getopt</a></code>(3)  </p>
<h2>COLOPHON</h2>
<p> This page is part of release 5.10 of the Linux <i>man-pages</i> project. A description of the project, information about reporting bugs, and the latest version of this page, can be found at <a rel="nofollow" href="https://www.kernel.org/doc/man-pages/.">https://www.kernel.org/doc/man-pages/.</a> </p>
