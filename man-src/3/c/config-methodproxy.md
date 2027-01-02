---
title: "Config::MethodProxy(3)"
name: "config-methodproxy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-methodproxy/"
description: "Config::MethodProxy – A backwards compatibility shim for Data::MethodProxy."
---

<p>Config::MethodProxy – A backwards compatibility shim for Data::MethodProxy.</p> <h2>DESCRIPTION</h2>
<p>This module's distribution has been renamed to &quot;Data-MethodProxy&quot; and this module itself has been turned into a shell of a shim over Data::MethodProxy.</p>
<p>Use Data::MethodProxy directly, not this module.</p>
<p>This module will be removed once a reasonable amount of time has passed and any reverse dependencies have gone away or deamed ignorable.</p> <h2>FUNCTIONS</h2>
<p>Only the &quot;apply_method_proxies&quot; function is exported by default.</p> <h3>apply_method_proxies</h3>
<p>This calls &quot;render&quot; in Data::MethodProxy.</p> <h3>is_method_proxy</h3>
<p>This calls &quot;is_valid&quot; in Data::MethodProxy.</p> <h3>call_method_proxy</h3>
<p>This calls &quot;call&quot; in Data::MethodProxy.</p> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in Data::MethodProxy.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in Data::MethodProxy.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in Data::MethodProxy.</p>
