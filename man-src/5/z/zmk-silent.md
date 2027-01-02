---
title: "zmk.Silent(5)"
name: "zmk-silent"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zmk-silent/"
description: "Silent – module for supporting silent rules"
---

<p><code>Silent</code> – module for supporting silent rules</p> <h2>SYNOPSIS</h2>
<pre><code>include z.mk
$(eval $(call ZMK.Import,Silent))</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Silent</code> module, once <i>imported</i>, provides functions and variables for supporting <i>silent rules</i>. Silent rules are a configuration option, trading precision of the exact commands used by the build system, for better visibility of warnings and other output. When enabled, actual commands executed by Make are hidden and a symbolic representation replaced with a symbolic representation devoid of details.</p>
<p>Silent rules are usually a configuration option of a specific build workspace. To enable, execute the <i>configure</i> script with the option <i>--enable-silent-rules</i>.</p> <h2>TARGETS</h2>
<p>This module does not provide any targets.</p> <h2>VARIABLES</h2>
<p>This module provides the following variables.</p> <h3>Silent.Active</h3>
<p>The global silent mode toggle. Any non-empty value enables silent rules. This is automatically configured by the <code>Configure</code> module.</p> <h3>Silent.Command</h3>
<p>Expands to <i>@</i> when silent rules are active. Can be placed in front of commands of a make rule to cause make not to echo the command itself. It should be paired with <code>Silent.Say</code> for the complete experience.</p> <h3>Silent.Say</h3>
<p>Function expanding to a shell command printing the 1st and 2nd argument. The first argument should be the symbolic name of the tool, such as CC or LD. The second argument should be the resulting file, i.e. $@.</p> <h2>EXAMPLES</h2>
<p>A hypothetical rule for compiling .foo files to .fooobj files, supporting silent rules, might look like this.</p> <pre>include z.mk
$(eval $(call ZMK.Import,Silent))

%.fooobj: %.foo
    $(eval $(call Silent.Say,FOOCC,$@))
    $(Silent.Command)foocc -c $^ -o $@</pre> <h2>HISTORY</h2>
<p>The <code>Silent</code> module first appeared in zmk 0.4</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
