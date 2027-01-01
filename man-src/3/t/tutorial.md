---
title: "tutorial(3)"
name: "tutorial"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tutorial/"
description: "tutorial – libConfuse Tutorial"
---

<p>tutorial – libConfuse Tutorial</p>

<p>This tutorial introduces libConfuse by gradually extending a small example program. The numbered listings below are in the doc/ directory.</p>
 <h2>Introducing libConfuse in an existing program</h2>
<p>Consider this simple program:</p>

<pre>#include &lt;stdio.h&gt;
int main(void)
{
    printf(&quot;Hello, World!\n&quot;);
    return 0;
}
</pre>
<p>Simple enough, but we want to extend the program so we can greet others. Maybe we don't want to greet the whole world, just our neighbour. We use libConfuse to let the user decide whom to greet.</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;confuse.h&gt;
int main(void)
{
    cfg_opt_t opts[] =
    {
        CFG_STR(&quot;target&quot;, &quot;World&quot;, CFGF_NONE),
        CFG_END()
    };
    cfg_t *cfg;
    cfg = cfg_init(opts, CFGF_NONE);
    if(cfg_parse(cfg, &quot;hello.conf&quot;) == CFG_PARSE_ERROR)
        return 1;
    printf(&quot;Hello, %s!\n&quot;, cfg_getstr(cfg, &quot;target&quot;));
    cfg_free(cfg);
    return 0;
}
</pre>
<p>All programs using libConfuse must first include the <b>confuse.h</b><b> header file. This is done on line 2.</b></p>

<p>On line 6 - 10, the options that should be recognized are defined in an array of <b>cfg_opt_t</b><b> structs. This is passed to the </b>cfg_init()<b> function on line 13. The resulting </b><b>cfg_t</b><b> context is used by </b>cfg_parse()<b>, which reads the configuration file &quot;hello.conf&quot;. When reading the configuration file, only options defined in the array of options passed to </b>cfg_init()<b> are recognized.</b></p>

<p>The friendly greeting is now replaced with a parameter read from the configuration file. The value of the target option is retrieved with <b>cfg_getstr</b>(cfg, &quot;target&quot;)<b>.</b></p>

<p>Lets take a look at the configuration file hello.conf:</p>

<pre># this is the configuration file for the hello program
target = &quot;Neighbour&quot;</pre>
<p>Here, the target option is set to the string value &quot;Neighbour&quot;. What if the configuration file was empty or didn't exist? Then the default value for the target option would be used. When we initialized our options, the second parameter to the <b>CFG_STR()</b><b> macro specified the default value. Thus, if no </b>target<b> option was specified in the configuration file, the hello program would have printed the standard greeting &quot;Hello, World&quot;.</b></p>
 <h3>Environment variables in values</h3>
<p>What else can we do in the configuration file? We can set the value to an environment variable:</p>

<pre>target = ${USER}</pre>
<p>This results in the hello program greeting the user who runs it. On some systems, the USER variable might not be available, so we want to specify a default value in those cases:</p>

<pre>target = ${USER:-User}</pre>
<p>Now, if the USER environment variable is unset, the string &quot;User&quot; will be used instead.</p> <h2>Other types of options</h2>
<p>Of course, not only strings can be specified in the configuration file. libConfuse can parse strings, integers, booleans and floating point values. These are the fundamental values, and they are all also available as lists. We'll talk more about lists in the next chapter.</p>

<p>The macros used to initialize a string, integer, boolean and a float is, respectively, <b>CFG_STR()</b><b>, </b><b>CFG_INT()</b><b>, </b><b>CFG_BOOL()</b><b>, </b><b>CFG_FLOAT()</b><b> and </b>CFG_PTR()<b>. All macros take three parameters: the name of the option, a default value and flags. To retrieve the values, use </b>cfg_getstr()<b>, </b>cfg_getint()<b>, </b>cfg_getbool()<b>, </b>cfg_getfloat()<b> or </b>cfg_getptr()<b>, respectively.</b></p>

<p>Let's introduce an integer option that tells us how many times to print the greeting:</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;confuse.h&gt;
int main(void)
{
    cfg_opt_t opts[] =
    {
        CFG_STR(&quot;target&quot;, &quot;World&quot;, CFGF_NONE),
        CFG_INT(&quot;repeat&quot;, 1, CFGF_NONE),
        CFG_END()
    };
    cfg_t *cfg;
    int repeat;
    cfg = cfg_init(opts, CFGF_NONE);
    if(cfg_parse(cfg, &quot;hello.conf&quot;) == CFG_PARSE_ERROR)
        return 1;
    repeat = cfg_getint(cfg, &quot;repeat&quot;);
    while(repeat--)
        printf(&quot;Hello, %s!\n&quot;, cfg_getstr(cfg, &quot;target&quot;));
    cfg_free(cfg);
    return 0;
}
</pre>
<p>Here we have used the <b>CFG_INT()</b><b> macro to initialize an integer option named &quot;repeat&quot;. The default value is 1 as in the standard greeting. The value is retrieved with </b>cfg_getint()<b>.</b></p>

<p>Integer values may be written in different bases: decimal by default, hexadecimal with a 0x prefix, octal with a leading 0, and binary with a 0b prefix. For example 42, 0x2a, 052 and 0b101010 all specify the same value.</p>

<p>A plain <b>CFG_INT()</b><b> stores its value in a C </b>long int<b>, so its width follows the platform: 64 bits on most 64-bit systems, but only 32 bits on 32-bit platforms, where values outside the signed 32-bit range do not fit. It is also always signed. When you need a defined width or an unsigned value, use the fixed-width macros instead: </b><b>CFG_INT8()</b><b>, </b><b>CFG_INT16()</b><b>, </b><b>CFG_INT32()</b><b> and </b><b>CFG_INT64()</b><b>, or their unsigned counterparts </b><b>CFG_UINT8()</b><b> through </b><b>CFG_UINT64()</b><b>. These have the same width on every platform and reject out-of-range values while parsing.</b></p>

<p>But, wait a moment, what if the user specified a negative value for &quot;repeat&quot;? Or a too large positive value? libConfuse can handle that with a so-called validating callback. We'll come back to this problem in <b>Validating callback functions</b>, but we will first take a look at lists.</p>
 <h2>Introducing lists</h2>
<p>That was easy. Now let's extend the program a bit so we can greet more than one &quot;target&quot;. We'd like to be able to specify a list of targets to greet.</p>

<p>The list versions of the initialization macros are named <b>CFG_STR_LIST()</b><b>, </b><b>CFG_INT_LIST()</b><b>, </b><b>CFG_BOOL_LIST()</b><b> and </b><b>CFG_FLOAT_LIST()</b><b>. They take the same parameters as the non-list versions, except the default value must be a string surrounded by curly braces.</b></p>

<p>The modified program is shown below:</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;confuse.h&gt;
int main(void)
{
    cfg_opt_t opts[] =
    {
        CFG_STR_LIST(&quot;targets&quot;, &quot;{World}&quot;, CFGF_NONE),
        CFG_INT(&quot;repeat&quot;, 1, CFGF_NONE),
        CFG_END()
    };
    cfg_t *cfg;
    int repeat;
    int i;
    cfg = cfg_init(opts, CFGF_NONE);
    if(cfg_parse(cfg, &quot;hello.conf&quot;) == CFG_PARSE_ERROR)
        return 1;
    repeat = cfg_getint(cfg, &quot;repeat&quot;);
    while(repeat--)
    {
        printf(&quot;Hello&quot;);
        for(i = 0; i &lt; cfg_size(cfg, &quot;targets&quot;); i++)
            printf(&quot;, %s&quot;, cfg_getnstr(cfg, &quot;targets&quot;, i));
        printf(&quot;!\n&quot;);
    }
    cfg_free(cfg);
    return 0;
}
</pre>
<p>Three things are a bit different here. First, the macro to initialize the &quot;targets&quot; option is <b>CFG_STR_LIST()</b><b>. This tells libConfuse that &quot;targets&quot; is a list of strings. Second, the default value in the second parameter is surrounded by curly braces. This is needed to indicate to libConfuse where the list of values ends.</b></p>

<p>The third change is in the printing of the greeting. First we print the &quot;Hello&quot; string. Then we loop through all values found for the &quot;targets&quot; option. The number of values is retrieved with the cfg_size() function. The string values are then retrieved with cfg_getnstr(), which is an indexed version of cfg_getstr(). In fact, cfg_getstr() is equivalent to cfg_getnstr() with an index of zero.</p>

<p>In the configuration file hello.conf, we can now specify a list of targets to greet:</p>

<pre># this is the configuration file for the hello program
targets = {&quot;Life&quot;, &quot;Universe&quot;, &quot;Everything&quot;}
repeat = 1</pre>
<p>The output of the hello program, run with the above configuration file, is: &quot;Hello, Life, Universe, Everything!&quot;</p>

<p>Again, if no targets were configured, the greeting would have been the standard &quot;Hello, World!&quot;.</p>

<p>Lists use curly braces by default. If you prefer JSON-style square brackets, pass <b>CFGF_JSON_LISTS</b><b> to </b>cfg_init()<b> and both forms work:</b></p>

<pre>targets = [ &quot;Life&quot;, &quot;Universe&quot;, &quot;Everything&quot; ]</pre>
<p>With the flag set, cfg_print() writes lists with [ ] too. One caveat: a value of a list option that contains a bracket must then be quoted (targets = &quot;foo[0]&quot;, [ &quot;[::1]&quot; ]). Values inside { } and non-list options are unaffected.</p>
 <h2>Using sections</h2>
<p>So far, we have only use a flat configuration file. libConfuse can also handle sections to build a hierarchy of options. Sections can be used to group options in logical blocks, and those blocks can (optionally) be specified multiple times.</p>

<p>Sections are initialized with the <b>CFG_SEC()</b><b> macro. It also takes three parameters: the name of the option, an array of options allowed in the section and flags.</b></p>

<p>We'll extend the, now rather complex, hello program so we can do other kinds of greetings, not just &quot;Hello&quot;. Each greeting will have its own settings for targets and repeat.</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;confuse.h&gt;
int main(void)
{
    cfg_opt_t greet_opts[] =
    {
        CFG_STR_LIST(&quot;targets&quot;, &quot;{World}&quot;, CFGF_NONE),
        CFG_INT(&quot;repeat&quot;, 1, CFGF_NONE),
        CFG_END()
    };
    cfg_opt_t opts[] =
    {
        CFG_SEC(&quot;greeting&quot;, greet_opts, CFGF_TITLE | CFGF_MULTI),
        CFG_END()
    };
    cfg_t *cfg, *cfg_greet;
    int repeat;
    int i, j;
    cfg = cfg_init(opts, CFGF_NONE);
    if(cfg_parse(cfg, &quot;hello.conf&quot;) == CFG_PARSE_ERROR)
        return 1;
    for(j = 0; j &lt; cfg_size(cfg, &quot;greeting&quot;); j++)
    {
        cfg_greet = cfg_getnsec(cfg, &quot;greeting&quot;, j);
        repeat = cfg_getint(cfg_greet, &quot;repeat&quot;);
        while(repeat--)
        {
            printf(&quot;%s&quot;, cfg_title(cfg_greet));
            for(i = 0; i &lt; cfg_size(cfg_greet, &quot;targets&quot;); i++)
                printf(&quot;, %s&quot;, cfg_getnstr(cfg_greet, &quot;targets&quot;, i));
            printf(&quot;!\n&quot;);
        }
    }
    cfg_free(cfg);
    return 0;
}
</pre>
<p>We have renamed the option array from &quot;opts&quot; to &quot;greet_opts&quot;, and introduced a new &quot;opts&quot; array that only has one option: a &quot;greeting&quot; section. The second parameter of the <b>CFG_SEC()</b><b> macro points to the old greeting options &quot;targets&quot; and &quot;repeat&quot;.</b></p>

<p>We have also used a couple of flags to alter the behaviour of the section: <b>CFGF_TITLE</b><b> means that a greeting section should have a title and the </b><b>CFGF_MULTI</b><b> flag tells libConfuse that this section may be specified multiple times in the configuration file. The title of a section is retrieved with the </b>cfg_title()<b> function.</b></p>

<p>The outmost loop (with index j) now loops through all given sections in the configuration file. We retrieve a section with a cfg_getnsec() call. The value returned is a pointer to a <b>cfg_t</b><b> struct, the same type as returned by </b>cfg_init()<b>. Thus we can use the ordinary value retrieval functions </b>cfg_getstr()<b>, </b>cfg_getint()<b> and so on to retrieve values of options inside the section.</b></p>

<p>Ok, so how does the configuration file look like for this setup?</p>

<pre># this is the configuration file for the hello program
greeting Hello
{
    targets = {&quot;Life&quot;, &quot;Universe&quot;, &quot;Everything&quot;}
    repeat = 1
}
greeting Bye
{
    targets = {Adams}
    repeat = 1
}</pre>
<p>The program will loop through the sections in the order specified in the configuration file. First it will find the &quot;Hello&quot; section. It prints the title of the section, &quot;Hello&quot;, retrieved with cfg_title(). Then the targets are printed just as in the previous examples, but this time the values are retrieved from the cfg_greet section. Next, the section titled &quot;Bye&quot; is found, and the values are retrieved from that section.</p>

<p>When run, the program produces the following:</p>

<pre>$ ./listing5
Hello, Life, Universe, Everything!
Bye, Adams!
$</pre> <h2>Parsing from internal buffers</h2>
<p>So far, we have only parsed configuration data from files. libConfuse can also parse buffers, or in-memory character strings. We will use this to fix a problem in the previous code.</p>

<p>The problem is that without a configuration file, the hello program will not print anything. We want it to at least print the standard greeting &quot;Hello, World!&quot; if no configuration file is available.</p>

<p>We can't have a default value for a section that can be specified multiple times (ie, a section with the <b>CFGF_MULTI</b><b> flag set). Instead we will parse a default configuration string if no section has been parsed:</b></p>

<pre>#include &lt;stdio.h&gt;
#include &lt;confuse.h&gt;
int main(void)
{
    /* ... setup options ... */
    cfg = cfg_init(opts, CFGF_NONE);
    cfg_parse(cfg, &quot;hello.conf&quot;);
    if(cfg_size(cfg, &quot;greeting&quot;) == 0)
    {
        cfg_parse_buf(cfg, &quot;greeting Hello {}&quot;);
    }
    /* ... print the greetings ... */
}</pre>
<p>Only the changes from the previous code is shown here. We check if the size of the &quot;greeting&quot; section is zero (ie, no section has been defined). In that case we call cfg_parse_buf() to parse a default in-memory string &quot;greeting Hello {}&quot;. This string defines a greeting section with title Hello, but without any sub-options. This way we rely on the default values of the (sub-)options &quot;targets&quot; and &quot;repeat&quot;.</p>

<p>When this program is run, it issues the well-known standard greeting &quot;Hello, World!&quot; if no configuration file is present.</p> <h2>Validating callback functions</h2>
<p>Remember the problem about a negative or too large &quot;repeat&quot; value in <b>Other types of options</b>? The code that prints the greeting has those lines:</p>

<pre>...
repeat = cfg_getint(cfg_greet, &quot;repeat&quot;);
while(repeat--)
...</pre>
<p>The repeat variable is defined as an int, a signed integer. If the user specified a negative repeat value in the configuration file, this code would continue to decrease the repeat variable until it eventually underflowed.</p>

<p>We'll fix this by not allowing a negative value in the configuration file. Of course we could first just check if the value is negative and then abort, using cfg_getint() and a test. But we will use a validating callback function instead. This way cfg_parse() will return an error directly when parsing the file, additionally indicating on which line the error is.</p>

<p>A validating callback function is defined as:</p>

<pre>typedef int (*cfg_validate_callback_t)(cfg_t *cfg, cfg_opt_t *opt);</pre>
<p>This function takes two arguments: the section and the option. It should return 0 on success (ie, the value validated ok). All other values indicates an error, and the parsing is aborted. The callback function should notify the error itself, for example by calling cfg_error().</p>

<p>Here is the code for the callback function:</p>

<pre>int validate_unsigned_int(cfg_t *cfg, cfg_opt_t *opt)
{
    int value = cfg_opt_getnint(opt, cfg_opt_size(opt) - 1);
    if(value &lt; 0)
    {
        cfg_error(cfg, &quot;integer option '%s' must be positive in section '%s'&quot;,
                opt-&gt;name, cfg-&gt;name);
        return -1;
    }
    return 0;
}
</pre>
<p>Only the last value is validated, because libConfuse will call this function once for every value corresponding to the option. Since the &quot;repeat&quot; option is not a list, we could instead have used cfg_opt_getint(opt) to retrieve the only value. However, if we later want to use this callback to validate an integer list, it is already lists-aware.</p>
 <h3>Installing the callback</h3>
<p>The validating callback is installed with cfg_set_validate_func(). It is called with a string specifying which option is affected, and a pointer to the callback function. To specify an option in a subsection, the section and the option must be separated with a vertical bar (&quot;|&quot;).</p>

<p>We're now also looking at the return code from cfg_parse() to verify that the parsing was successful. The complete program is now:</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;confuse.h&gt;
int validate_unsigned_int(cfg_t *cfg, cfg_opt_t *opt)
{
    int value = cfg_opt_getnint(opt, cfg_opt_size(opt) - 1);
    if(value &lt; 0)
    {
        cfg_error(cfg, &quot;integer option '%s' must be positive in section '%s'&quot;,
                opt-&gt;name, cfg-&gt;name);
        return -1;
    }
    return 0;
}
int main(void)
{
    cfg_opt_t greet_opts[] =
    {
        CFG_STR_LIST(&quot;targets&quot;, &quot;{World}&quot;, CFGF_NONE),
        CFG_INT(&quot;repeat&quot;, 1, CFGF_NONE),
        CFG_END()
    };
    cfg_opt_t opts[] =
    {
        CFG_SEC(&quot;greeting&quot;, greet_opts, CFGF_TITLE | CFGF_MULTI),
        CFG_END()
    };
    cfg_t *cfg, *cfg_greet;
    int repeat;
    int i, j;
    cfg = cfg_init(opts, CFGF_NONE);
    cfg_set_validate_func(cfg, &quot;greeting|repeat&quot;, validate_unsigned_int);
    if(cfg_parse(cfg, &quot;hello.conf&quot;) == CFG_PARSE_ERROR)
        return 1;
    for(j = 0; j &lt; cfg_size(cfg, &quot;greeting&quot;); j++)
    {
        cfg_greet = cfg_getnsec(cfg, &quot;greeting&quot;, j);
        repeat = cfg_getint(cfg_greet, &quot;repeat&quot;);
        while(repeat--)
        {
            printf(&quot;%s&quot;, cfg_title(cfg_greet));
            for(i = 0; i &lt; cfg_size(cfg_greet, &quot;targets&quot;); i++)
                printf(&quot;, %s&quot;, cfg_getnstr(cfg_greet, &quot;targets&quot;, i));
            printf(&quot;!\n&quot;);
        }
    }
    cfg_free(cfg);
    return 0;
}
</pre> <h2>Value parsing callback</h2>
<p>A value parsing callback is another kind of callback function available in libConfuse. This function is used to map a string into some other value. One example is to extend a boolean option to accept the values &quot;yes&quot;, &quot;no&quot; and &quot;ask&quot; (or perhaps &quot;true&quot;, &quot;false&quot; and &quot;maybe&quot;). Those values should be mapped to the integers 1, 2 and 3.</p>

<pre>typedef int (*cfg_callback_t)(cfg_t *cfg, cfg_opt_t *opt,
                              const char *value, void *result);</pre> <h2>Functions</h2>
<p>libConfuse supports functions to parse options that does not fit well in the general syntax. Functions can be called with a variable number of arguments. No data from the function or any arguments are stored by libConfuse after the function has run. It is up to the caller to process and/or save the data.</p>

<p>A function is defined with a <b>CFG_FUNC()</b><b> macro. It takes two arguments: the name of the function and a function callback. The callback is defined as:</b></p>

<pre>typedef int (*cfg_func_t)(cfg_t *cfg, cfg_opt_t *opt,
                          int argc, const char **argv);</pre> <h3>Predefined functions</h3>
<p>Currently there is only one pre-defined function: cfg_include(). This function includes another configuration file. Configuration data is immediately read from the included file, and is returned to the position right after the include() statement upon end of file.</p>

<p>To use this function, include a <b>CFG_FUNC()</b><b> entry in your options:</b></p>

<pre>cfg_opt_t opts[] = {
    CFG_FUNC(&quot;include&quot;, cfg_include),
    CFG_END()
};</pre>
<p>In the configuration file, it is used in the following way:</p>

<pre>include(&quot;included.conf&quot;)</pre>
