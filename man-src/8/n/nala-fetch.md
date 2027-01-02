---
title: "nala-fetch(8)"
name: "nala-fetch"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nala-fetch/"
description: "nala-fetch – Fetch fast mirrors to improve download speed"
---

<p>nala-fetch – Fetch fast mirrors to improve download speed</p> <h2>SYNOPSIS</h2>
<pre><code>nala fetch [--options]</code></pre><h2>DESCRIPTION</h2>
<p><b>nala</b> will fetch fast mirrors to improve download speed.</p>
<p><b>nala</b> parses the following files to find mirrors:</p> <p>For Debian <a href="https://mirror-master.debian.org/status/Mirrors.masterlist">https://mirror-master.debian.org/status/Mirrors.masterlist</a></p>
<p>For Ubuntu <a href="https://launchpad.net/ubuntu/+archivemirrors-rss">https://launchpad.net/ubuntu/+archivemirrors-rss</a></p>
<p>For Devuan <a href="https://pkgmaster.devuan.org/mirror_list.txt">https://pkgmaster.devuan.org/mirror_list.txt</a></p> <p>The resulting file of mirrors will be located at <i>/etc/apt/sources.list.d/nala-sources.list</i></p>
<p>When selecting mirrors in the interactive display, you can pass a comma or space separated list.</p>
<p>Examples:</p> <p>Specific List:</p> <p><i>1,2,3,4</i> Selects mirrors 1, 2, 3 and 4</p>
<p>Comma and spaces may be mixed in the input. <b>nala</b> will parse it all the same.</p>
<p><i>1,3 , 4 5</i> will select mirrors 1, 3, 4 and 5</p> <p>Range: <i>1..5</i> will select mirrors 1 through 5</p>
<p>Even Range: <i>0..1..5</i> selects 2 and 4</p>
<p>Odd Range: <i>1..1..5</i> selects 1, 3 and 5</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--debian</b></dt> 
<dd>Instead of auto detecting the distro and release, you can use this switch to specify a Debian release.</dd>
</dl> <p><b>nala fetch</b> <i>--debian sid</i></p> <dl> 
<dt><b>--ubuntu</b></dt> 
<dd>Much like <i>--debian</i> but for Ubuntu</dd>
</dl> <p><b>nala fetch</b> <i>--ubuntu jammy</i></p> <dl> 
<dt><b>--devuan</b></dt> 
<dd>Much like <i>--debian</i> but for Devuan</dd>
</dl> <p><b>nala fetch</b> <i>--devuan unstable</i></p> <dl> 
<dt><b>--https-only</b></dt> 
<dd><b>fetch</b> will only provide https mirrors.</dd> 
<dt><b>--auto</b></dt> 
<dd>Run <b>fetch</b> uninteractively. Will still prompt for overwriting the sources file if it exists.</dd> 
<dt><b>--fetches</b></dt> 
<dd>This controls the number of mirrors to fetch.</dd>
</dl> <p>With <i>--auto</i> this will default to 3 mirrors, and write as many mirrors as you specify to the file.</p>
<p>In the interactive version of <b>fetch</b>, this will default to 16 mirrors. Instead of controlling the amount of mirrors that will be written, it controls the amount of mirrors you are shown to select from.</p> <dl> 
<dt><b>--sources</b></dt> 
<dd>Add the source repos for the mirror, if it exists.</dd>
</dl> <p>By default <b>nala</b> will not include the source repos.</p> <dl> 
<dt><b>--non-free</b></dt> 
<dd>Add contrib and non-free components of the Debian mirrors.</dd>
</dl> <p>This switch does nothing on Ubuntu systems.</p> <dl> 
<dt><b>--debug</b></dt> 
<dd>Print helpful information for solving issues. If you're submitting a bug report try running the command again with <i>--debug</i> and providing the output to the devs, it may be helpful.</dd> 
<dt><b>-c</b>, <b>--country</b></dt> 
<dd>Specify your country to limit the mirror search using the 2 letter ISO country code.</dd>
</dl> <p>This option can be specified multiple times to increase the pool.</p>
<p>Example:</p> <p><b>nala fetch</b> <i>-c US -c CA</i></p> <dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Disable scrolling text and print extra information</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Shows this man page.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2021, 2022 Blake Lee</p>
