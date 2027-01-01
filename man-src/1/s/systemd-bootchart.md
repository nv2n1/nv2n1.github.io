---

title: "systemd-bootchart(1)"
name: "systemd-bootchart"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-bootchart/"
description: "systemd-bootchart – Boot performance graphing tool"
---

<p>systemd-bootchart – Boot performance graphing tool</p> <h2>DESCRIPTION</h2>
<p><b>systemd-bootchart</b> is a tool, usually run at system startup, that collects the CPU load, disk load, memory usage, as well as per-process information from a running system. Collected results are output as an SVG graph. Normally, systemd-bootchart is invoked by the kernel by passing <b>init=</b><b>/usr/lib/systemd/systemd-bootchart</b> on the kernel command line, adding <b>initcall_debug</b> to collect data on kernel init threads. systemd-bootchart will then fork the real init off to resume normal system startup, while monitoring and logging startup information in the background.</p>
<p>After collecting a certain amount of data (usually 15-30 seconds, default 20 s) the logging stops and a graph is generated from the logged information. This graph contains vital clues as to which resources are being used, in which order, and where possible problems exist in the startup sequence of the system. It is essentially a more detailed version of the <b>systemd-analyze plot</b> function.</p>
<p>Of course, bootchart can also be used at any moment in time to collect and graph some data for an amount of time. It is recommended to use the <b>--rel</b> switch in this case.</p>
<p>Bootchart does not require root privileges, and will happily run as a normal user.</p>
<p>Bootchart graphs are by default written time-stamped in /run/log and saved to the journal with <i>MESSAGE_ID=9f26aa562cf440c2b16c773d0479b518</i>. Journal field <i>BOOTCHART=</i> contains the bootchart in SVG format.</p> <h2>INVOCATION</h2>
<p><b>systemd-bootchart</b> can be invoked in several different ways:</p>
<p><i>Kernel invocation</i></p>
<p>The kernel can invoke <b>systemd-bootchart</b> instead of the init process. In turn, <b>systemd-bootchart</b> will invoke <b>/usr/lib/systemd/systemd</b>. Data will be collected on kernel init threads and also processes including the services started by systemd.</p>
<p><i>systemd unit</i></p>
<p>A unit file is provided, <b>systemd-bootchart.service</b>. If enabled when the system starts it will collect data on processes including the services started by systemd.</p>
<p><i>Started as a standalone program</i></p>
<p>One can execute <b>systemd-bootchart</b> as normal application from the command line. In this mode it is highly recommended to pass the <b>-r</b> flag in order to not graph the time elapsed since boot and before systemd-bootchart was started, as it may result in extremely large graphs. The time elapsed since boot might also include any time that the system was suspended.</p> <h2>OPTIONS</h2>
<p>These options can also be set in the /etc/systemd/bootchart.conf file. See <b><a href="/docs/linux/man/5-bootchart-conf/">bootchart.conf</a></b>(5).</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>-n</b>, <b>--sample </b><b></b><i>N</i></p>
<p>Specify the number of samples, <i>N</i>, to record. Samples will be recorded at intervals defined with <b>--freq</b>.</p>
<p><b>-f</b>, <b>--freq </b><b></b><i>f</i></p>
<p>Specify the sample log frequency, a positive real <i>f</i>, in Hz. Most systems can cope with values up to 25-50 without creating too much overhead.</p>
<p><b>-r</b>, <b>--rel</b></p>
<p>Use relative times instead of absolute times. This is useful for using bootchart at post-boot time to profile an already booted system. Without this option the graph would become extremely large. If set, the horizontal axis starts at the first recorded sample instead of time 0.0.</p>
<p><b>-F</b>, <b>--no-filter</b></p>
<p>Disable filtering of tasks that did not contribute significantly to the boot. Processes that are too short-lived (only seen in one sample) or that do not consume any significant CPU time (less than 0.001 s) will not be displayed in the output graph.</p>
<p><b>-C</b>, <b>--cmdline</b></p>
<p>Display the full command line with arguments of processes, instead of only the process name.</p>
<p><b>-g</b>, <b>--control-group</b></p>
<p>Display process control group</p>
<p><b>-o</b>, <b>--output </b><b></b><i>path</i></p>
<p>Specify the output directory for the graphs. By default, bootchart writes the graphs to /run/log.</p>
<p><b>-i</b>, <b>--init </b><b></b><i>path</i></p>
<p>Use this init binary. Defaults to <b>/usr/lib/systemd/systemd</b>.</p>
<p><b>-p</b>, <b>--pss</b></p>
<p>Enable logging and graphing of processes' PSS (Proportional Set Size) memory consumption. See filesystems/proc.txt in the kernel documentation for an explanation of this field.</p>
<p><b>-e</b>, <b>--entropy</b></p>
<p>Enable logging and graphing of the kernel random entropy pool size.</p>
<p><b>-x</b>, <b>--scale-x </b><b></b><i>N</i></p>
<p>Horizontal scaling factor for all variable graph components.</p>
<p><b>-y</b>, <b>--scale-y </b><b></b><i>N</i></p>
<p>Vertical scaling factor for all variable graph components.</p> <h2>OUTPUT</h2>
<p><b>systemd-bootchart</b> generates SVG graphs. In order to render those on a graphical display any SVG capable viewer can be used. It should be noted that the SVG render engines in most browsers (including Chrome and Firefox) are many times faster than dedicated graphical applications like Gimp and Inkscape. Just point your browser at <b>file:///run/log/</b>!</p> <h2>HISTORY</h2>
<p>This version of bootchart was implemented from scratch, but is inspired by former bootchart incantations:</p>
<p><i>Original bash</i></p>
<p>The original bash/shell code implemented bootchart. This version created a compressed tarball for processing with external applications. This version did not graph anything, only generated data.</p>
<p><i>Ubuntu C Implementation</i></p>
<p>This version replaced the shell version with a fast and efficient data logger, but also did not graph the data.</p>
<p><i>Java bootchart</i></p>
<p>This was the original graphing application for charting the data, written in java.</p>
<p><i>pybootchartgui.py</i></p>
<p>pybootchart created a graph from the data collected by either the bash or C version.</p>
<p>The version of bootchart you are using now combines both the data collection and the charting into a single application, making it more efficient and simpler. There are no longer any timing issues with the data collector and the grapher, as the graphing cannot be run until the data has been collected. Also, the data kept in memory is reduced to the absolute minimum needed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-bootchart-conf/">bootchart.conf</a></b>(5)</p> <h2>BUGS</h2>
<p>systemd-bootchart does not get the model information for the hard drive unless the root device is specified with root=/dev/sdxY. Using UUIDs or PARTUUIDs will boot fine, but the hard drive model will not be added to the chart.</p>
<p>For bugs, please contact the author and current maintainer:</p>
<p>Auke Kok &lt;auke-jan.h.kok@intel.com&gt;</p>
