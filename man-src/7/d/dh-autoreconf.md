---
title: "dh-autoreconf(7)"
name: "dh-autoreconf"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dh-autoreconf/"
description: "dh-autoreconf – debhelper add-on to run autoreconf during build"
---

<p>dh-autoreconf – debhelper add-on to run autoreconf during build</p> <h2>DESCRIPTION</h2>
<p>The dh-autoreconf package provides a sequence addon for debhelper 7 and is enabled by default since compatibility level 10. For earlier compatibility levels it can be enabled in the following way:</p>

<pre>    #!/usr/bin/make -f
    %:
        dh $@ --with autoreconf
</pre>
<p>This will call dh_autoreconf prior to dh_auto_configure and will call dh_autoreconf_clean before dh_clean.</p>
<p>For more information on how to control the autoreconf process or how to other possible options, read the <b><a href="/docs/linux/man/1-dh_autoreconf/">dh_autoreconf</a></b>(1) and <b><a href="/docs/linux/man/1-dh_autoreconf_clean/">dh_autoreconf_clean</a></b>(1) manual pages.</p> <h2>TIPS AND EXAMPLES</h2> <h3>PATCHING LTMAIN.SH FOR AS-NEEDED LINKER FLAGS</h3>
<p>You can add support for -Wl,--as-needed to ltmain.sh (at least for those ltmain.sh scripts changed during autoreconf) by passing the argument <b>--as-needed</b> to dh_autoreconf, as demonstrated in the following example:</p>

<pre>    override_dh_autoreconf:
        dh_autoreconf --as-needed
</pre>
<p>For more information about this feature, see <b><a href="/docs/linux/man/1-dh_autoreconf/">dh_autoreconf</a></b>(1)</p> <h3>RUNNING MULTIPLE COMMANDS WITH DH_AUTORECONF</h3>
<p>Please note that you may run dh_autoreconf only once. If you need to run multiple commands, you can put the commands into a script or your debian/rules file and then pass the name of your script to dh_autoreconf. For example, if your script is called debian/autogen.sh, you can put the following into your debian/rules if you use dh:</p>

<pre>    override_dh_autoreconf:
        dh_autoreconf debian/autogen.sh
</pre> <h2>CAVEATS</h2>
<p>dh_autoreconf is mostly a superset of the dh_update_autotools_config debhelper command included in debhelper since version 9.20160115. When using the dh sequencer, dh_update_autotools_config is run before dh_autoreconf and updates the config.guess and config.sub files. This is required in cases where autoreconf does not update config.guess and config.sub itself.</p>
<p>From time to time, there might be a short breakage for those using automatic ltmain.sh patching, when the patch no longer applies to the ltmain.sh.</p>
<p>You can only run dh_autoreconf once. Future versions may be able to be run multiple times, but this requires slightly more planning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1), <b><a href="/docs/linux/man/1-dh_autoreconf/">dh_autoreconf</a></b>(1), <b><a href="/docs/linux/man/1-dh_autoreconf_clean/">dh_autoreconf_clean</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Julian Andres Klode &lt;jak@debian.org&gt;</p>
