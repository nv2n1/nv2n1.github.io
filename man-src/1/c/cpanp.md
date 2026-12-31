---

title: "cpanp(1)"
name: "cpanp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpanp/"
description: "cpanp – The CPANPLUS launcher"
---

<p>cpanp – The CPANPLUS launcher</p> <h2>SYNOPSIS</h2>
<p>cpanp</p><p>cpanp [-]a [ --[no-]option... ] author...</p><p>cpanp [-]mfitulrcz [ --[no-]option... ] module...</p><p>cpanp [-]d [ --[no-]option... ] [ --fetchdir=... ] module...</p><p>cpanp [-]xb [ --[no-]option... ]</p><p>cpanp [-]o [ --[no-]option... ] [ module... ]</p><h2>DESCRIPTION</h2>
<p>This script launches the <b>CPANPLUS</b> utility to perform various operations from the command line. If it's invoked without arguments, an interactive shell is executed by default.</p>
<p>Optionally, it can take a single-letter switch and one or more arguments, to perform the associated action on each argument. A summary of the available commands is listed below; &quot;cpanp -h&quot; provides a detailed list.</p>

<pre>    h                   # help information
    v                   # version information
    a AUTHOR ...        # search by author(s)
    m MODULE ...        # search by module(s)
    f MODULE ...        # list all releases of a module
    i MODULE ...        # install module(s)
    t MODULE ...        # test module(s)
    u MODULE ...        # uninstall module(s)
    d MODULE ...        # download module(s)
    l MODULE ...        # display detailed information about module(s)
    r MODULE ...        # display README files of module(s)
    c MODULE ...        # check for module report(s) from cpan-testers
    z MODULE ...        # extract module(s) and open command prompt in it
    x                   # reload CPAN indices
    o [ MODULE ... ]    # list installed module(s) that aren't up to date
    b                   # write a bundle file for your configuration
</pre>
<p>Each command may be followed by one or more <i>options</i>. If preceded by &quot;no&quot;, the corresponding option will be set to 0, otherwise it's set to 1.</p>
<p>Example: To skip a module's tests,</p>

<pre>    cpanp -i --skiptest MODULE ...
</pre>
<p>Valid options for most commands are &quot;cpantest&quot;, &quot;debug&quot;, &quot;flush&quot;, &quot;force&quot;, &quot;prereqs&quot;, &quot;storable&quot;, &quot;verbose&quot;, &quot;md5&quot;, &quot;signature&quot;, and &quot;skiptest&quot;; the 'd' command also accepts &quot;fetchdir&quot;. Please consult CPANPLUS::Configure for an explanation to their meanings.</p>
<p>Example: To download a module's tarball to the current directory,</p>

<pre>    cpanp -d --fetchdir=. MODULE ...
</pre>
