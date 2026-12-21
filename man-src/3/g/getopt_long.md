---

title: "getopt_long(3)"
name: "getopt_long"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt_long/"
description: "getopt_long – parse command-line options"
---

<p>getopt_long – parse command-line options</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE
#include &lt;getopt.h&gt;
int getopt_long(int argc, char *argv[],
           const char *optstring,
           const struct option *longopts, int *longindex);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getopt_long</b>() function works like <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3) except that it also accepts long options, started with two dashes. (If the program accepts only long options, then <i>optstring</i> should be specified as an empty string (&quot;&quot;), not NULL.) Long option names may be abbreviated if the abbreviation is unique or is an exact match for some defined option. A long option may take a parameter, of the form <b>--arg=param</b> or <b>--arg param</b>.</p>
<p><i>longopts</i> is a pointer to the first element of an array of <i>struct option</i> declared in <i>&lt;getopt.h&gt;</i> as</p>

<pre>struct option {
    const char *name;
    int         has_arg;
    int        *flag;
    int         val;
};
</pre><p>The meanings of the different fields are:</p>
<dl> 
<dt><i>name</i></dt> 
<dd>is the name of the long option.</dd> 
<dt><i>has_arg</i></dt> 
<dd>is: <b>no_argument</b> (or 0) if the option does not take an argument; <b>required_argument</b> (or 1) if the option requires an argument; or <b>optional_argument</b> (or 2) if the option takes an optional argument.</dd> 
<dt><i>flag</i></dt> 
<dd>specifies how results are returned for a long option. If <i>flag</i> is NULL, then <b>getopt_long</b>() returns <i>val</i>. (For example, the calling program may set <i>val</i> to the equivalent short option character.) Otherwise, <b>getopt_long</b>() returns 0, and <i>flag</i> points to a variable which is set to <i>val</i> if the option is found, but left unchanged if the option is not found.</dd> 
<dt><i>val</i></dt> 
<dd>is the value to return, or to load into the variable pointed to by <i>flag</i>.</dd>
</dl>
<p>The last element of the array has to be filled with zeros.</p>
<p>If <i>longindex</i> is not NULL, it points to a variable which is set to the index of the long option relative to <i>longopts</i>.</p>
<p>Its analogue to <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3)'s <i>optopt</i> is “<i>argv[(optind - 1)]</i>”.</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3).</p>
<p><b>getopt_long</b>() also returns the option character when a short option is recognized. For a long option, it returns <i>val</i> if <i>flag</i> is NULL, and 0 otherwise. Error and -1 returns are the same as for <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3), plus '?' for an ambiguous match or an extraneous parameter.</p> <h2>ENVIRONMENT</h2>
<p>See <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getopt_long ()</td> <td>Thread safety</td> <td>MT-Unsafe race:getopt env</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>EXAMPLES</h2>
<p>The following example program illustrates the use of <b>getopt_long</b>() with most of its features.</p>

<pre>#include &lt;getopt.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    int c;
    int digit_optind = 0;
    for (;;) {
        int this_option_optind = optind ? optind : 1;
        int option_index = 0;
        static struct option long_options[] = {
            {&quot;add&quot;,     required_argument, 0,  0 },
            {&quot;append&quot;,  no_argument,       0,  0 },
            {&quot;delete&quot;,  required_argument, 0,  0 },
            {&quot;verbose&quot;, no_argument,       0,  0 },
            {&quot;create&quot;,  required_argument, 0, 'c'},
            {&quot;file&quot;,    required_argument, 0,  0 },
            {0,         0,                 0,  0 }
        };
        c = getopt_long(argc, argv, &quot;abc:d:012&quot;,
                        long_options, &amp;option_index);
        if (c == -1)
            break;
        switch (c) {
        case 0:
            printf(&quot;option %s&quot;, long_options[option_index].name);
            if (optarg)
                printf(&quot; with arg %s&quot;, optarg);
            printf(&quot;\n&quot;);
            break;
        case '0':
        case '1':
        case '2':
            if (digit_optind != 0 &amp;&amp; digit_optind != this_option_optind)
              printf(&quot;digits occur in two different argv-elements.\n&quot;);
            digit_optind = this_option_optind;
            printf(&quot;option %c\n&quot;, c);
            break;
        case 'a':
            printf(&quot;option a\n&quot;);
            break;
        case 'b':
            printf(&quot;option b\n&quot;);
            break;
        case 'c':
            printf(&quot;option c with value '%s'\n&quot;, optarg);
            break;
        case 'd':
            printf(&quot;option d with value '%s'\n&quot;, optarg);
            break;
        case '?':
            break;
        default:
            printf(&quot;?? getopt returned character code 0%o ??\n&quot;, c);
        }
    }
    if (optind &lt; argc) {
        printf(&quot;non-option ARGV-elements: &quot;);
        while (optind &lt; argc)
            printf(&quot;%s &quot;, argv[optind++]);
        printf(&quot;\n&quot;);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-getopt/">getopt</a></b>(1), <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3), <b><a href="/docs/linux/man/3-getopt_long_only/">getopt_long_only</a></b>(3), <b><a href="/docs/linux/man/3-getsubopt/">getsubopt</a></b>(3)</p>
