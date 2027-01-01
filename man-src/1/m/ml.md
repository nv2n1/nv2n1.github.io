---
title: "ml(1)"
name: "ml"
section: "1"
letter: "m"
url: "/docs/linux/man/1-ml/"
description: "ml – handy command interface to the Modules package"
---

<p>ml – handy command interface to the Modules package</p> <h2>SYNOPSIS</h2>
<p>ml [switches] [sub-command [sub-command-args]]</p><p>ml [switches] [[-]modulefile...]</p><h2>DESCRIPTION</h2>
<p><b>ml</b> is a user interface to the Modules package. The Modules package provides for the dynamic modification of the user's environment via <i>modulefiles</i>.</p>
<p><b>ml</b> acts as a shortcut command to the <b>module</b> command thus it supports all the command line switches and module sub-commands that are supported by <b>module</b>.</p>
<p><b>ml</b> also provides handy shortcuts to list currently loaded modulefiles, when no argument is provided to <b>ml</b>; to load modulefiles, when modulefile names are passed right after <b>ml</b> command name; to unload modulefiles, when modulefile names prefixed by a minus sign (<b>-</b>) are passed right after <b>ml</b> command name.</p>
<p>Multiple modulefiles to load and to unload can be specified on a single <b>ml</b> command line. In this situation unloads are treated first in specified order, then loads are processed also in specified order (see <i>EXAMPLES</i> section below).</p>
<p>If an error occurs among either modulefile loads or unloads, command line processing is stopped and every unloads and loads performed are rolled back. Conversely, if <b>ml</b> is removed from <i>abort_on_error</i> configuration option list or if <i>--force</i> option is set, unload and load sequence continues: already achieved module evaluations are kept and unload then load sequence is resumed with the remaining modulefiles.</p>
<p><b>ml</b> command line is parsed first to match every known command line switches or module sub-commands. So to load a modulefile via the <b>ml</b> shortcut syntax, modulefile name should not equal a module sub-command name. Moreover to unload a modulefile via the <b>ml</b> shortcut syntax, modulefile name should not equal a command line switch short name.</p>
<p>See the <i>DESCRIPTION</i> section in <i>module</i> for the list of supported command line switches and module sub-commands.</p> <h2>EXAMPLES</h2>
<p>Loading modulefile <b>foo</b> then look at currently loaded modulefiles:</p> 
<pre>$ ml foo
$ ml
Currently Loaded Modulefiles:
 1) foo
</pre>
<p>Unloading modulefile <b>foo</b> then list modulefiles still loaded:</p> 
<pre>$ ml -foo
$ ml
No Modulefiles Currently Loaded.
</pre>
<p>Mixing load and unload of modulefiles in a single command. All specified unloads are processed first then loads are performed:</p> 
<pre>$ ml -v -foo bar -baz qux
Unloading foo
Unloading baz
Loading bar
Loading qux
</pre>
<h2>EXIT STATUS</h2>
<p>The <b>ml</b> command exits with <b>0</b> if its execution succeed. Elsewhere <b>1</b> is returned.</p> <h2>ENVIRONMENT</h2>
<p>See the <i>ENVIRONMENT</i> section in <i>module</i> for the list of supported environment variables.</p> <h2>SEE ALSO</h2>
<p><i>module</i>, <i>modulefile</i>, <i>envml</i></p> <h2>COPYRIGHT</h2>
<p>1996-2025, Modules Contributors</p>
