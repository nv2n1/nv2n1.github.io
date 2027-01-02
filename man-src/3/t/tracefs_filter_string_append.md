---
title: "tracefs_filter_string_append(3)"
name: "tracefs_filter_string_append"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_filter_string_append/"
description: "tracefs_filter_string_append, tracefs_filter_string_verify, tracefs_event_filter_apply, tracefs_event_filter_clear – Add, verify and apply event filters"
---

<p>tracefs_filter_string_append, tracefs_filter_string_verify, tracefs_event_filter_apply, tracefs_event_filter_clear – Add, verify and apply event filters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
int tracefs_filter_string_append(struct tep_event *event, char **filter,
                                 struct tracefs_filter type, const char *field,
                                 enum tracefs_synth_compare compare, const char *val);
int tracefs_filter_string_verify(struct tep_event *event, const char *filter, char **err);
int tracefs_event_filter_apply(struct tracefs_instance *instance, struct tep_event *event, const char *filter);
int tracefs_event_filter_clear(struct tracefs_instance *instance, struct tep_event *event);</code></pre><h2>DESCRIPTION</h2>
<p><b>tracefs_filter_string_append</b>() is a way to create and verify event filters for a given event. It will verify that the <i>field</i> belongs to the event and that the <i>compare</i> option that is used is valid for the type of the field, as well as <i>val</i>. For the <i>type</i> that is not of <b>TRACEFS_FILTER_COMPARE</b>, it will build the logical string and also make sure that the syntax is correct. For example, there are no more close parenthesis than open parenthesis. An AND (&amp;&amp;) or OR (||) is not misplaced, etc.</p>
<p><b>tracefs_synth_append_start_filter</b>() creates a filter or appends to it for the starting event. Depending on <i>type</i>, it will build a string of tokens for parenthesis or logic statemens, or it may add a comparison of <i>field</i> to <i>val</i> based on <i>compare</i>.</p>
<p>If <i>type</i> is: <b>TRACEFS_FILTER_COMPARE</b> - See below <b>TRACEFS_FILTER_AND</b> - Append &quot;&amp;&amp;&quot; to the filter <b>TRACEFS_FILTER_OR</b> - Append &quot;||&quot; to the filter <b>TRACEFS_FILTER_NOT</b> - Append &quot;!&quot; to the filter <b>TRACEFS_FILTER_OPEN_PAREN</b> - Append &quot;(&quot; to the filter <b>TRACEFS_FILTER_CLOSE_PAREN</b> - Append &quot;)&quot; to the filter</p>
<p><i>field</i>, <i>compare</i>, and <i>val</i> are ignored unless <i>type</i> is equal to <b>TRACEFS_FILTER_COMPARE</b>, then _compare will be used for the following:</p>
<p><b>TRACEFS_COMPARE_EQ</b> - <i>field</i> == <i>val</i></p>
<p><b>TRACEFS_COMPARE_NE</b> - <i>field</i> != <i>val</i></p>
<p><b>TRACEFS_COMPARE_GT</b> - <i>field</i> &gt; <i>val</i></p>
<p><b>TRACEFS_COMPARE_GE</b> - <i>field</i> &gt;= <i>val</i></p>
<p><b>TRACEFS_COMPARE_LT</b> - <i>field</i> &lt; <i>val</i></p>
<p><b>TRACEFS_COMPARE_LE</b> - <i>field</i> &lt;= <i>val</i></p>
<p><b>TRACEFS_COMPARE_RE</b> - <i>field</i> ~ &quot;<i>val</i>&quot; : where <i>field</i> is a string.</p>
<p><b>TRACEFS_COMPARE_AND</b> - <i>field</i> &amp; <i>val</i> : where <i>field</i> is a flags field.</p>
<p><b>tracefs_filter_string_verify</b>() will parse <i>filter</i> to make sure that the fields are for the <i>event</i>, and that the syntax is correct. If there’s an error in the syntax, and <i>err</i> is not NULL, then it will be allocated with an error message stating what was found wrong with the filter. <i>err</i> must be freed with <b>free</b>().</p>
<p><b>tracefs_event_filter_apply</b>() applies given <i>filter</i> string on <i>event</i> in given <i>instance</i>.</p>
<p><b>tracefs_event_filter_clear</b>() clear all filters on <i>event</i> in given <i>instance</i>.</p> <h2>RETURN VALUE</h2>
<p><b>tracefs_filter_string_append</b>() returns 0 on success and -1 on error.</p>
<p><b>tracefs_filter_string_verify</b>() returns 0 on success and -1 on error. if there is an error, and <i>errno</i> is not <b>ENOMEM</b>, then <i>err</i> is allocated and will contain a string describing what was found wrong with <i>filter</i>. <i>err</i> must be freed with <b>free</b>().</p>
<p><b>tracefs_event_filter_apply</b>() returns 0 on success and -1 on error.</p>
<p><b>tracefs_event_filter_clear</b>() returns 0 on success and -1 on error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &lt;ctype.h&gt;
#include &lt;tracefs.h&gt;
static void usage(char **argv)
{
        fprintf(stderr, &quot;usage: %s [system] event filter\n&quot;, argv[0]);
        exit(-1);
}
int main (int argc, char **argv)
{
        struct tep_handle *tep;
        struct tep_event *event;
        const char *system = NULL;
        const char *event_name;
        const char *filter;
        char *new_filter = NULL;
        char *err = NULL;
        int i;
        if (argc &lt; 3)
                usage(argv);
        if (argc &lt; 4) {
                event_name = argv[1];
                filter = argv[2];
        } else {
                system = argv[1];
                event_name = argv[2];
                filter = argv[3];
        }
        /* Load all events from the system */
        tep = tracefs_local_events(NULL);
        if (!tep) {
                perror(&quot;tep&quot;);
                exit(-1);
        }
        event = tep_find_event_by_name(tep, system, event_name);
        if (!event) {
                fprintf(stderr, &quot;Event %s%s%s not found\n&quot;,
                        system ? system : &quot;&quot; , system ? &quot; &quot; : &quot;&quot;,
                        event_name);
                exit(-1);
        }
        if (tracefs_filter_string_verify(event, filter, &amp;err) &lt; 0) {
                perror(&quot;tracecfs_event_verify_filter&quot;);
                if (err)
                        fprintf(stderr, &quot;%s&quot;, err);
                free(err);
                exit(-1);
        }
        for (i = 0; filter[i]; i++) {
                char buf[strlen(filter)];
                char *field = NULL;
                char *val = NULL;
                enum tracefs_filter type;
                enum tracefs_compare compare = 0;
                int start_i, n;
                int quote;
                bool backslash;
                while (isspace(filter[i]))
                        i++;
                switch(filter[i]) {
                case '(':
                        type = TRACEFS_FILTER_OPEN_PAREN;
                        break;
                case ')':
                        type = TRACEFS_FILTER_CLOSE_PAREN;
                        break;
                case '!':
                        type = TRACEFS_FILTER_NOT;
                        break;
                case '&amp;':
                        type = TRACEFS_FILTER_AND;
                        i++;
                        break;
                case '|':
                        type = TRACEFS_FILTER_OR;
                        i++;
                        break;
                default:
                        type = TRACEFS_FILTER_COMPARE;
                        while (isspace(filter[i]))
                                i++;
                        start_i = i;
                        for (; filter[i]; i++) {
                                switch(filter[i]) {
                                case 'a' ... 'z':
                                case 'A' ... 'Z':
                                case '0' ... '9':
                                case '_':
                                        continue;
                                }
                                break;
                        }
                        n = i - start_i;
                        field = buf;
                        strncpy(field, filter + start_i, n);
                        field[n++] = '\0';
                        val = buf + n;
                        while (isspace(filter[i]))
                                i++;
                        start_i = i;
                        switch(filter[i++]) {
                        case '&gt;':
                                compare = TRACEFS_COMPARE_GT;
                                if (filter[i] == '=') {
                                        i++;
                                        compare = TRACEFS_COMPARE_GE;
                                }
                                break;
                        case '&lt;':
                                compare = TRACEFS_COMPARE_LT;
                                if (filter[i] == '=') {
                                        i++;
                                        compare = TRACEFS_COMPARE_LE;
                                }
                                break;
                        case '=':
                                compare = TRACEFS_COMPARE_EQ;
                                i++;
                                break;
                        case '!':
                                compare = TRACEFS_COMPARE_NE;
                                i++;
                                break;
                        case '~':
                                compare = TRACEFS_COMPARE_RE;
                                break;
                        case '&amp;':
                                compare = TRACEFS_COMPARE_AND;
                                break;
                        }
                        while (isspace(filter[i]))
                                i++;
                        quote = 0;
                        backslash = false;
                        start_i = i;
                        for (; filter[i]; i++) {
                                if (quote) {
                                        if (backslash)
                                                backslash = false;
                                        else if (filter[i] == '\\')
                                                backslash = true;
                                        else if (filter[i] == quote)
                                                quote = 0;
                                        continue;
                                }
                                switch(filter[i]) {
                                case '&quot;': case '\'':
                                        quote = filter[i];
                                        continue;
                                case 'a' ... 'z':
                                case 'A' ... 'Z':
                                case '0' ... '9':
                                case '_':
                                        continue;
                                }
                                break;
                        }
                        n = i - start_i;
                        strncpy(val, filter + start_i, n);
                        val[n] = '\0';
                        break;
                }
                n = tracefs_filter_string_append(event, &amp;new_filter, type,
                                                field, compare, val);
                if (n &lt; 0) {
                        fprintf(stderr, &quot;Failed making new filter:\n'%s'\n&quot;,
                                new_filter ? new_filter : &quot;(null)&quot;);
                        exit(-1);
                }
        }
        if (tracefs_event_filter_apply(NULL, event, new_filter))
                fprintf(stderr, &quot;Failed to apply filter on event&quot;);
        tep_free(tep);
        printf(&quot;Created new filter: '%s'\n&quot;, new_filter);
        free(new_filter);
        exit(0);
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1), <b>tracefs_hist_alloc</b>(3), <b>tracefs_hist_alloc_2d</b>(3), <b>tracefs_hist_alloc_nd</b>(3), <b>tracefs_hist_free</b>(3), <b>tracefs_hist_add_key</b>(3), <b>tracefs_hist_add_value</b>(3), <b>tracefs_hist_add_name</b>(3), <b>tracefs_hist_start</b>(3), <b>tracefs_hist_destory</b>(3), <b>tracefs_hist_add_sort_key</b>(3), <b>tracefs_hist_sort_key_direction</b>(3)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;
<b>sameeruddin shaik</b> &lt;<b>sameeruddin.shaik8@gmail.com</b>[3]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[4]&gt;</p> <h2>LICENSE</h2>
<p>libtracefs is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2020 VMware, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
<dl> 
<dt> 2.</dt> 
<dd>tz.stoyanov@gmail.com</dd>
</dl>
<p>mailto:tz.stoyanov@gmail.com</p>
<dl> 
<dt> 3.</dt> 
<dd>sameeruddin.shaik8@gmail.com</dd>
</dl>
<p>mailto:sameeruddin.shaik8@gmail.com</p>
<dl> 
<dt> 4.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
