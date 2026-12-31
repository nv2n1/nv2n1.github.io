---

title: "radeontop(1)"
name: "radeontop"
section: "1"
letter: "r"
url: "/docs/linux/man/1-radeontop/"
description: "radeontop – tool to show GPU utilization"
---

<p>radeontop – tool to show GPU utilization</p> <h2>SYNOPSIS</h2>
<pre><code>radeontop [-chmv] [-b bus] [-d file] [-l limit] [-i secs] [-p device] [-t ticks]</code></pre><h2>DESCRIPTION</h2>
<p>RadeonTop shows the utilization of your GPU, both in general and by blocks.</p>
<p>Supported cards are R600 and up.</p> <h2>OPTIONS</h2>
<p><b>-b, --bus </b><b></b><i>bus</i></p>
<p>If you have multiple cards, use this parameter to select a specific one. For lspci output <i>01:00.0 VGA compatible controller</i>, bus would be <i>1</i>.</p>
<p><b>-c, --color</b></p>
<p>Enables colorized output.</p>
<p><b>-d, --dump </b><b></b><i>file</i></p>
<p>Instead of displaying the data, dump it to <i>file</i>. Use <i>-</i> for stdout. The file is appended to, so it’s safe to specify the same filename for consecutive runs.</p><p>Use <i>SIGTERM</i> or <i>SIGINT</i> for graceful termination.</p> <p><b>-h, --help</b></p>
<p>Displays help.</p>
<p><b>-i, --dump-interval </b><b></b><i>seconds</i></p>
<p>Wait for N seconds between data output.</p>
<p><b>-l, --limit </b><b></b><i>limit</i></p>
<p>Quit after dumping <i>limit</i> lines. Only valid in dump mode. Default is to dump until terminated; use <i>SIGTERM</i> or <i>SIGINT</i> for graceful termination.</p>
<p><b>-m, --mem</b></p>
<p>Forces the use of the /dev/mem path, in case autodetection fails. Useful for the proprietary driver.</p>
<p><b>-p, --path </b><b></b><i>device</i></p>
<p>Open the DRM device node specified by <i>device</i> path. Usually it is located at /dev/dri/card0 or /dev/drm0. If this option used, --bus and --mem are ignored.</p>
<p><b>-t, --ticks </b><b></b><i>ticks</i></p>
<p>How many times per second to sample the data. The default is 120. Higher numbers mean more accurate output and more overhead.</p>
<p><b>-v, --version</b></p>
<p>Displays the program version.</p> <h2>INTERACTIVE COMMANDS</h2>
<p><b>C, c</b></p>
<p>Toggle colorized output.</p>
<p><b>Q, q</b></p>
<p>Quit.</p> <h2>RESOURCES</h2>
<p>See http://github.com/clbr/radeontop</p>
