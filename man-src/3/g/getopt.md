---

title: "getopt(3)"
name: "getopt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt/"
description: "getopt, optarg, optind, opterr, optopt – Parse command-line options"
---

<p>getopt, optarg, optind, opterr, optopt – Parse command-line options</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int getopt(int argc, char *argv[],
           const char *optstring);
extern char *optarg;
extern int optind, opterr, optopt;</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getopt():</p><pre><code>    _POSIX_C_SOURCE &gt;= 2 || _XOPEN_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getopt</b>() function parses the command-line arguments. Its arguments <i>argc</i> and <i>argv</i> are the argument count and array as passed to the <i>main</i>() function on program invocation. An element of <i>argv</i> that starts with '-' (and is not exactly &quot;-&quot; or &quot;--&quot;) is an option element. The characters of this element (aside from the initial '-') are option characters. If <b>getopt</b>() is called repeatedly, it returns successively each of the option characters from each of the option elements.</p>
<p>The variable <i>optind</i> is the index of the next element to be processed in <i>argv</i>. The system initializes this value to 1. The caller can reset it to 1 to restart scanning of the same <i>argv</i>, or when scanning a new argument vector.</p>
<p>If <b>getopt</b>() finds another option character, it returns that character, updating the external variable <i>optind</i> and a static variable <i>nextchar</i> so that the next call to <b>getopt</b>() can resume the scan with the following option character or <i>argv</i>-element.</p>
<p>If there are no more option characters, <b>getopt</b>() returns -1. Then <i>optind</i> is the index in <i>argv</i> of the first <i>argv</i>-element that is not an option.</p>
<p><i>optstring</i> is a string containing the legitimate option characters. A legitimate option character is any visible one byte <b><a href="/docs/linux/man/7-ascii/">ascii</a></b>(7) character (for which <b><a href="/docs/linux/man/3-isgraph/">isgraph</a></b>(3) would return nonzero) that is not '-', ':', or ';'. If such a character is followed by a colon, the option requires an argument, so <b>getopt</b>() places a pointer to the following text in the same <i>argv</i>-element, or the text of the following <i>argv</i>-element, in <i>optarg</i>. Two colons mean an option takes an optional arg; if there is text in the current <i>argv</i>-element (i.e., in the same word as the option name itself, for example, &quot;-oarg&quot;), then it is returned in <i>optarg</i>, otherwise <i>optarg</i> is set to zero. This is a GNU extension. If <i>optstring</i> contains <b>W</b> followed by a semicolon, then <b>-W foo</b> is treated as the long option <b>--foo</b>. (The <b>-W</b> option is reserved by POSIX.2 for implementation extensions.) This behavior is a GNU extension, not available with libraries before glibc 2.</p>
<p>By default, <b>getopt</b>() permutes the contents of <i>argv</i> as it scans, so that eventually all the nonoptions are at the end. Two other scanning modes are also implemented. If the first character of <i>optstring</i> is '+' or the environment variable <b>POSIXLY_CORRECT</b> is set, then option processing stops as soon as a nonoption argument is encountered. If '+' is not the first character of <i>optstring</i>, it is treated as a normal option. If <b>POSIXLY_CORRECT</b> behavior is required in this case <i>optstring</i> will contain two '+' symbols. If the first character of <i>optstring</i> is '-', then each nonoption <i>argv</i>-element is handled as if it were the argument of an option with character code 1. (This is used by programs that were written to expect options and other <i>argv</i>-elements in any order and that care about the ordering of the two.) The special argument &quot;--&quot; forces an end of option-scanning regardless of the scanning mode.</p>
<p>While processing the option list, <b>getopt</b>() can detect two kinds of errors: (1) an option character that was not specified in <i>optstring</i> and (2) a missing option argument (i.e., an option at the end of the command line without an expected argument). Such errors are handled and reported as follows:</p>
<dl> 
<dt>•</dt> 
<dd>By default, <b>getopt</b>() prints an error message on standard error, places the erroneous option character in <i>optopt</i>, and returns '?' as the function result.</dd> 
<dt>•</dt> 
<dd>If the caller has set the global variable <i>opterr</i> to zero, then <b>getopt</b>() does not print an error message. The caller can determine that there was an error by testing whether the function return value is '?'. (By default, <i>opterr</i> has a nonzero value.)</dd> 
<dt>•</dt> 
<dd>If the first character (following any optional '+' or '-' described above) of <i>optstring</i> is a colon (':'), then <b>getopt</b>() likewise does not print an error message. In addition, it returns ':' instead of '?' to indicate a missing option argument. This allows the caller to distinguish the two different types of errors.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>If an option was successfully found, then <b>getopt</b>() returns the option character. If all command-line options have been parsed, then <b>getopt</b>() returns -1. If <b>getopt</b>() encounters an option character that was not in <i>optstring</i>, then '?' is returned. If <b>getopt</b>() encounters an option with a missing argument, then the return value depends on the first character in <i>optstring</i>: if it is ':', then ':' is returned; otherwise '?' is returned.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>POSIXLY_CORRECT</b></dt> 
<dd>If this is set, then option processing stops as soon as a nonoption argument is encountered.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getopt ()</td> <td>Thread safety</td> <td>MT-Unsafe race:getopt env</td> </tr>
</table> <h2>VERSIONS</h2>
<p>POSIX specifies that the <i>argv</i> array argument should be <i>const</i>, but these functions permute its elements unless the environment variable <b>POSIXLY_CORRECT</b> is set. <i>const</i> is used in the actual prototype to be compatible with other systems; however, this page doesn't show the qualifier, to avoid confusing readers.</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>getopt</b>()</dt> 
<dd>POSIX.1-2008.</dd>
<dd>The use of '+' and '-' in <i>optstring</i> is a GNU extension.</dd></dl> <h2>HISTORY</h2>
<dl> 
<dt><b>getopt</b>()</dt> 
<dd>POSIX.1-2001, and POSIX.2.</dd>
</dl>
<p>On some older implementations, <b>getopt</b>() was declared in <i>&lt;stdio.h&gt;</i>. SUSv1 permitted the declaration to appear in either <i>&lt;unistd.h&gt;</i> or <i>&lt;stdio.h&gt;</i>. POSIX.1-1996 marked the use of <i>&lt;stdio.h&gt;</i> for this purpose as LEGACY. POSIX.1-2001 does not require the declaration to appear in <i>&lt;stdio.h&gt;</i>.</p>
<p>Very old versions of glibc were affected by a <a href="https://sourceware.org/git/?p=glibc.git;a=commitdiff;h=bf079e19f50d64aa5e05"><b>_</b><i>PID</i><b>_GNU_nonoption_argv_flags_</b> environment variable</a>.</p> <h2>NOTES</h2>
<p>A program that scans multiple argument vectors, or rescans the same vector more than once, and wants to make use of GNU extensions such as '+' and '-' at the start of <i>optstring</i>, or changes the value of <b>POSIXLY_CORRECT</b> between scans, must reinitialize <b>getopt</b>() by resetting <i>optind</i> to 0, rather than the traditional value of 1. (Resetting to 0 forces the invocation of an internal initialization routine that rechecks <b>POSIXLY_CORRECT</b> and checks for GNU extensions in <i>optstring</i>.)</p>
<p>Command-line arguments are parsed in strict order meaning that an option requiring an argument will consume the next argument, regardless of whether that argument is the correctly specified option argument or simply the next option (in the scenario the user mis-specifies the command line). For example, if <i>optstring</i> is specified as &quot;1n:&quot; and the user specifies the command line arguments incorrectly as <i>prog -n -1</i>, the <i>-n</i> option will be given the <b>optarg</b> value &quot;-1&quot;, and the <i>-1</i> option will be considered to have not been specified.</p> <h2>EXAMPLES</h2> <h3>getopt()</h3>
<p>The following trivial example program uses <b>getopt</b>() to handle two program options: <i>-n</i>, with no associated value; and <i>-t val</i>, which expects an associated value.</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    int flags, opt;
    int nsecs, tfnd;
    nsecs = 0;
    tfnd = 0;
    flags = 0;
    while ((opt = getopt(argc, argv, &quot;nt:&quot;)) != -1) {
        switch (opt) {
        case 'n':
            flags = 1;
            break;
        case 't':
            nsecs = atoi(optarg);
            tfnd = 1;
            break;
        default: /* '?' */
            fprintf(stderr, &quot;Usage: %s [-t nsecs] [-n] name\n&quot;,
                    argv[0]);
            exit(EXIT_FAILURE);
        }
    }
    printf(&quot;flags=%d; tfnd=%d; nsecs=%d; optind=%d\n&quot;,
           flags, tfnd, nsecs, optind);
    if (optind &gt;= argc) {
        fprintf(stderr, &quot;Expected argument after options\n&quot;);
        exit(EXIT_FAILURE);
    }
    printf(&quot;name argument = %s\n&quot;, argv[optind]);
    /* Other code omitted */
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-getopt/">getopt</a></b>(1), <b><a href="/docs/linux/man/3-getopt_long/">getopt_long</a></b>(3), <b><a href="/docs/linux/man/3-getopt_long_only/">getopt_long_only</a></b>(3), <b><a href="/docs/linux/man/3-getsubopt/">getsubopt</a></b>(3)</p>
