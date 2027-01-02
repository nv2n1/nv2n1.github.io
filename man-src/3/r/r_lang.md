---
title: "r_lang(3)"
name: "r_lang"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_lang/"
description: "r_lang – Scripting language support library for radare2"
---

<p><code>r_lang</code> – Scripting language support library for radare2</p> <h2>SYNOPSIS</h2>
<p>Use this section to show the public header and the basic include needed to build against the r_lang API; it gives the minimal compile-time view of the library.</p><pre><code>#include &lt;r_lang.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Readers will find here a concise overview of the goals and structure of the r_lang module: a plugin-driven runtime that lets radare2 host and run scripts and REPLs from multiple languages.</p>
<p>The <code>r_lang</code> library provides scripting language support for radare2 through a plugin-based system. It allows executing code in various programming languages within the radare2 environment, enabling automation, custom commands, and extensions.</p>
<p>At the heart of the API is <var>struct r_lang_t</var>, which manages loaded language plugins, user pointers and execution sessions. Language implementations register a <var>struct r_lang_plugin_t</var>, supplying callbacks for initialization, running code, running files, interactive prompts and cleanup.</p> <h2>INITIALIZATION</h2>
<p>This section documents how to create and destroy an r_lang handle and how to associate runtime state (typically a pointer to an RCore instance) with it.</p>
<p>Create a new language instance:</p> <pre>RLang *lang = r_lang_new();</pre> <p>Set user pointer (usually RCore):</p> <pre>r_lang_set_user_ptr(lang, core);</pre> <p>Free when done:</p> <pre>r_lang_free(lang);</pre> <h2>EXECUTION</h2>
<p>Use these calls to select a language plugin, execute code buffers, or invoke script files. The typical host (radare2) selects a plugin then calls one of the run helpers shown below.</p>
<p>Select a language:</p> <pre>r_lang_use(lang, &quot;qjs&quot;); // QuickJS JavaScript</pre> <p>Execute code string:</p> <pre>const char *code = &quot;console.log('Hello from r2!');&quot;;
r_lang_run_string(lang, code);</pre> <p>Execute code with length:</p> <pre>r_lang_run(lang, code, strlen(code));</pre> <p>Execute script file:</p> <pre>r_lang_run_file(lang, &quot;script.js&quot;);</pre> <h2>INTERACTIVE MODE</h2>
<p>Interactive features (REPLs) are implemented per-plugin and can be entered via the generic prompt helper; this is the place to learn how to start a language REPL from the embedding application.</p>
<p>Start interactive prompt:</p> <pre>r_lang_prompt(lang); // Interactive REPL</pre> <h2>ARGUMENTS</h2>
<p>Scripts that expect positional arguments receive them via the argv helpers; the API lets hosts set argc/argv before invoking a file or an entry callback.</p>
<p>Set command-line arguments for scripts:</p> <pre>char *argv[] = {&quot;script.js&quot;, &quot;arg1&quot;, &quot;arg2&quot;};
r_lang_set_argv(lang, 3, argv);</pre> <h2>DEFINITIONS</h2>
<p>Use the definitions API to expose host pointers and typed variables to language runtimes; the host can add and remove named definitions visible to scripts.</p>
<p>Define variables accessible from scripts:</p> <pre>int value = 42;
r_lang_define(lang, &quot;int&quot;, &quot;my_var&quot;, &amp;value);</pre> <p>Remove definition:</p> <pre>r_lang_undef(lang, &quot;my_var&quot;);</pre> <h2>LANGUAGES</h2>
<p>This section highlights notable, supported language entry points rather than exhaustively listing every plugin. It focuses on the two integration styles commonly used by radare2: an embedded VM and native C plugin/script support.</p>
<ul> <li>JavaScript: a native QuickJS (`qjs`) plugin is available and is the canonical embedded scripting VM inside radare2. Use `r_lang_use(..., &quot;qjs&quot;)` to select it and `r_lang_run_string` / `r_lang_run_file` to execute code.</li> <li>C scripts: the C plugin compiles a `.c` file into a shared library, opens the resulting library, resolves an `entry` symbol and calls it with the current `RCore *` (stored in `r_lang-&gt;user`) and the configured `argc, argv`. The C entry must have the signature `void entry(RCore *core, int argc, const char **argv)`.</li>
</ul> <h2>EXAMPLES</h2>
<p>The examples below show common usage patterns observed in the radare2 core: invoking QuickJS code, running inline expressions via the `#!` hashbang helper, and how C scripts are compiled and invoked with the host `RCore` pointer.</p>
<p>Execute JavaScript code:</p> <pre>#include &lt;r_lang.h&gt;

int main() {
    RLang *lang = r_lang_new();
    r_lang_use(lang, &quot;qjs&quot;);

    const char *js_code = R&quot;js(
        console.log(&quot;Hello from JavaScript!&quot;);
        var addr = 0x1000;
        console.log(&quot;Address: 0x&quot; + addr.toString(16));
    )js&quot;;

    r_lang_run_string(lang, js_code);
    r_lang_free(lang);
    return 0;
}</pre> <p>Define and use variables:</p> <pre>RLang *lang = r_lang_new();
int my_int = 12345;
r_lang_define(lang, &quot;int&quot;, &quot;global_var&quot;, &amp;my_int);

r_lang_use(lang, &quot;qjs&quot;);
r_lang_run_string(lang, &quot;console.log('Value: ' + global_var);&quot;);

r_lang_free(lang);</pre> <p>Execute script file:</p> <pre>r_lang_run_file(lang, &quot;script.js&quot;);</pre> <p>Hashbang and `-e` usage (used by the `#!` command in `libr/core/cmd_hash.inc.c`):</p> <pre>// the command handler implemented in libr/core/cmd_hash.inc.c parses `#!` lines
// and: selects the requested plugin (r_lang_get_by_name/r_lang_use_plugin),
// sets argv via r_lang_set_argv when file arguments are present, and either
// runs a file with r_lang_run_file or runs an expression with r_lang_run_string
// when `-e` is passed; expressions prefixed with `base64:` are decoded first.</pre> <p>C script example (how the C plugin runs code):</p> <pre>/* example.c */
#include &lt;r_core.h&gt;

void entry(RCore *core, int argc, const char **argv) {
    char *s = r_core_cmd_str (core, &quot;?E hello world&quot;);
    printf(&quot;%s&quot;, s);
    free (s);
}

/* The C plugin will compile this file to a shared library and call `entry` with
   the host RCore pointer (r_lang-&gt;user) and any argv configured via
   r_lang_set_argv(). */</pre> <h2>SEE ALSO</h2>
<p>r_core(3), r_util(3)</p>
