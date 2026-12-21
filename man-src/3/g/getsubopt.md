---

title: "getsubopt(3)"
name: "getsubopt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getsubopt/"
description: "getsubopt – parse suboption arguments from a string"
---

<p>getsubopt – parse suboption arguments from a string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int getsubopt(char **restrict optionp, char *const *restrict tokens,
              char **restrict valuep);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getsubopt():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.12: */ _POSIX_C_SOURCE &gt;= 200809L</code></pre><h2>DESCRIPTION</h2>
<p><b>getsubopt</b>() parses the list of comma-separated suboptions provided in <i>optionp</i>. (Such a suboption list is typically produced when <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3) is used to parse a command line; see for example the <i>-o</i> option of <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).) Each suboption may include an associated value, which is separated from the suboption name by an equal sign. The following is an example of the kind of string that might be passed in <i>optionp</i>:</p>

<pre><b>ro,name=xyz</b>
</pre><p>The <i>tokens</i> argument is a pointer to a NULL-terminated array of pointers to the tokens that <b>getsubopt</b>() will look for in <i>optionp</i>. The tokens should be distinct, null-terminated strings containing at least one character, with no embedded equal signs or commas.</p>
<p>Each call to <b>getsubopt</b>() returns information about the next unprocessed suboption in <i>optionp</i>. The first equal sign in a suboption (if any) is interpreted as a separator between the name and the value of that suboption. The value extends to the next comma, or (for the last suboption) to the end of the string. If the name of the suboption matches a known name from <i>tokens</i>, and a value string was found, <b>getsubopt</b>() sets <i>*valuep</i> to the address of that string. The first comma in <i>optionp</i> is overwritten with a null byte, so <i>*valuep</i> is precisely the &quot;value string&quot; for that suboption.</p>
<p>If the suboption is recognized, but no value string was found, <i>*valuep</i> is set to NULL.</p>
<p>When <b>getsubopt</b>() returns, <i>optionp</i> points to the next suboption, or to the null byte ('\0') at the end of the string if the last suboption was just processed.</p> <h2>RETURN VALUE</h2>
<p>If the first suboption in <i>optionp</i> is recognized, <b>getsubopt</b>() returns the index of the matching suboption element in <i>tokens</i>. Otherwise, -1 is returned and <i>*valuep</i> is the entire <i>name</i><b>[=</b><i>value</i><b>]</b> string.</p>
<p>Since <i>*optionp</i> is changed, the first suboption before the call to <b>getsubopt</b>() is not (necessarily) the same as the first suboption after <b>getsubopt</b>().</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getsubopt ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>Since <b>getsubopt</b>() overwrites any commas it finds in the string <i>*optionp</i>, that string must be writable; it cannot be a string constant.</p> <h2>EXAMPLES</h2>
<p>The following program expects suboptions following a &quot;-o&quot; option.</p>

<pre>#define _XOPEN_SOURCE 500
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;assert.h&gt;
int
main(int argc, char *argv[])
{
    enum {
        RO_OPT = 0,
        RW_OPT,
        NAME_OPT
    };
    char *const token[] = {
        [RO_OPT]   = &quot;ro&quot;,
        [RW_OPT]   = &quot;rw&quot;,
        [NAME_OPT] = &quot;name&quot;,
        NULL
    };
    char *subopts;
    char *value;
    int opt;
    int readonly = 0;
    int readwrite = 0;
    char *name = NULL;
    int errfnd = 0;
    while ((opt = getopt(argc, argv, &quot;o:&quot;)) != -1) {
        switch (opt) {
        case 'o':
            subopts = optarg;
            while (*subopts != '\0' &amp;&amp; !errfnd) {
                switch (getsubopt(&amp;subopts, token, &amp;value)) {
                case RO_OPT:
                    readonly = 1;
                    break;
                case RW_OPT:
                    readwrite = 1;
                    break;
                case NAME_OPT:
                    if (value == NULL) {
                        fprintf(stderr,
                                &quot;Missing value for suboption '%s'\n&quot;,
                                token[NAME_OPT]);
                        errfnd = 1;
                        continue;
                    }
                    name = value;
                    break;
                default:
                    fprintf(stderr,
                            &quot;No match found for token: /%s/\n&quot;, value);
                    errfnd = 1;
                    break;
                }
            }
            if (readwrite &amp;&amp; readonly) {
                fprintf(stderr,
                        &quot;Only one of '%s' and '%s' can be specified\n&quot;,
                        token[RO_OPT], token[RW_OPT]);
                errfnd = 1;
            }
            break;
        default:
            errfnd = 1;
        }
    }
    if (errfnd || argc == 1) {
        fprintf(stderr, &quot;\nUsage: %s -o &lt;suboptstring&gt;\n&quot;, argv[0]);
        fprintf(stderr,
                &quot;suboptions are 'ro', 'rw', and 'name=&lt;value&gt;'\n&quot;);
        exit(EXIT_FAILURE);
    }
    /* Remainder of program...  */
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3)</p>
