---

title: "wflinfo(1)"
name: "wflinfo"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wflinfo/"
description: "wflinfo – a utility for printing OpenGL or OpenGL ES driver information"
---

<p>wflinfo – a utility for printing OpenGL or OpenGL ES driver information</p> <h2>SYNOPSIS</h2>
<pre><code>wflinfo --platform platform --api api [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>wflinfo is utility which creates an OpenGL or OpenGL ES context using the waffle library and prints information about the context.</p> <h2>REQUIRED PARAMETERS</h2>
<p><b>-p</b> <i>platform</i> <br/> <b>--platform</b> <i>platform</i></p>
<p>Where <i>platform</i> is android, cgl, gbm, glx, surfaceless_egl (or short alias 'sl'), wayland, wgl, or x11_egl</p>
<p><b>-a</b> <i>api</i> <br/> <b>--api</b> <i>api</i></p>
<p>Where <i>api</i> is gl, gles1, gles2, or gles3</p> <h2>OPTIONS</h2>
<p><b>-V</b> <i>MAJOR.MINOR</i> <br/> <b>--version</b> <i>MAJOR.MINOR</i></p>
<p>For example --api gl --version 3.2 would request OpenGL 3.2</p>
<p><b>--profile</b> <i>profile</i></p>
<p>Where <i>profile</i> is core, compat or none</p>
<p><b>-v</b> <br/> <b>--verbose</b></p>
<p>Print more information</p>
<p><b>--forward-compatible</b></p>
<p>Request a forward compatible context be created</p>
<p><b>--debug-context</b></p>
<p>Request a debug context be created</p>
<p><b>-f</b> <i>format</i> <br/> <b>--format</b> <i>format</i></p>
<p>Choose the output format. Supported formats are 'original' (the default) and 'json'.</p><p>The JSON format is backwards-compatible across Waffle versions. Future Waffle versions may add new entries to the JSON output, but will not remove existing entries.</p> <p><b>-h</b> <br/> <b>--help</b></p>
<p>Print wflinfo usage information</p> <h2>EXAMPLES</h2>
<p>wflinfo --platform glx --api gl</p>
<p>wflinfo --platform x11_egl --api gl --version 3.2 --profile core</p>
<p>wflinfo --platform wayland --api gles3</p>
<p>wflinfo --platform gbm --api gl --version 3.2 --verbose</p>
<p>wflinfo -p gbm -a gl -V 3.2 -v</p> <h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7)</p> <h2>AUTHORS</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p>
<p><b>Jordan Justen</b> &lt;jordan.l.justen@intel.com&gt;</p>
<p>Contributor</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
