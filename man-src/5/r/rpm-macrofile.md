---
title: "rpm-macrofile(5)"
name: "rpm-macrofile"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rpm-macrofile/"
description: "rpm-macrofile – rpm macro file format"
---

<p><b>rpm-macrofile</b> - rpm macro file format</p> <h2>SYNOPSIS</h2>
<pre><code>%NAME[([OPTS]) BODY</code></pre><h2>DESCRIPTION</h2>
<p>Rpm macro files are used to define <b>rpm-macros</b>(7) in the global macro context. The two primary uses of macros are assisting packaging work, and configuring rpm behavior. A pre-determined set of macro files is read upon <b>rpm</b> library initialization as described in <b>rpm-config</b>(5) but they can also be loaded via the <b>%load</b> macro separately.</p>
<p>The format of a macro file is: the macro <i>NAME</i> prefixed with <b>%</b>, followed by whitespace and then the macro body, each new definition separated with a newline. The syntax is exactly the same as when using <b>%define</b>. See <b>rpm-macros</b>(7) for details on the macro syntax.</p>
<p>A trailing <b>\</b> indicates line continuation, but can be omitted inside macro bodies wrapped in a <b>%{macro:...}</b> block.</p>
<p>Lines starting with <b>#</b> or consisting solely of whitespace are ignored.</p>
<p>Reading a macro file is always fully declarative: no macros are ever expanded when reading a macro file.</p> <h2>EXAMPLES</h2> <h3>Example 1. Simple macro</h3> <pre>%mytool	/usr/bin/mytool-with-annoying-name</pre> <h3>Example 2. Multiline macro with a preceding comment</h3> <pre># Trailing %{nil} is handy for ensuring a newline at the end
%mycmd %{mytool} \
    --one \
    --with \
    --too \
    --many arguments \
%{nil}</pre> <h3>Example 3. Multiline parametric Lua macro:</h3> <pre>%myhelper() %{lua:
    function dostuff(arg)
        return 'do stuff to '..arg
    end
    print(dostuff(arg[1]))
}</pre> <h2>SEE ALSO</h2>
<p><b>rpm-config</b>(5) <b>rpmbuild-config</b>(5) <b>rpm-macros</b>(7)</p>
