---
title: "spi-config(1)"
name: "spi-config"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spi-config/"
description: "spi-config – set or query SPI configuration."
---

<p>spi-config – set or query SPI configuration.</p> <h2>SYNOPSIS</h2>
<pre><code>spi-config options...</code></pre><h2>DESCRIPTION</h2>
<p>Set or query the configuration of a SPI port.</p>
<dl> 
<dt><b>-d</b>, <b>--device</b>=<i>DEVICE</i></dt> 
<dd>use the given Linux spidev character device.</dd> 
<dt><b>-q</b>, <b>--query</b></dt> 
<dd>print the current configuration.</dd> 
<dt><b>-m</b>, <b>--mode</b>=<i>[0-3]</i></dt> 
<dd>set the spi mode (see SPI MODES below).</dd> 
<dt><b>-l</b>, <b>--lsb</b>=<i>{0,1}</i></dt> 
<dd>set LSB first (1) or MSB first (0).</dd> 
<dt><b>-b</b>, <b>--bits</b>=<i>[7...]</i></dt> 
<dd>set the number of bits per word.</dd> 
<dt><b>-s</b>, <b>--speed</b>=<i>FREQUENCY</i></dt> 
<dd>set clock frequency (in Hz).</dd> 
<dt><b>-r</b>, <b>--spirdy</b>=<i>{0,1}</i></dt> 
<dd>set the SPI READY mode flag.</dd> 
<dt><b>-s</b>, <b>--wait</b></dt> 
<dd>block, keeping the file descriptor open. See <b>WAIT OPTION</b> below.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display the help screen and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>display the version number and exit.  </dd>
</dl> <h3>SPI MODES</h3>
<dl> 
<dt>mode 0</dt> 
<dd>low iddle level, sample on leading edge.</dd> 
<dt>mode 1</dt> 
<dd>low iddle level, sample on trailing edge.</dd> 
<dt>mode 2</dt> 
<dd>high iddle level, sample on leading edge.</dd> 
<dt>mode 3</dt> 
<dd>high iddle level, sample on trailing edge.  </dd>
</dl> <h3>WAIT OPTION</h3>
<p>On some platforms, the speed is reset to a default value when the file descriptor is closed. To avoid this, one can use the <b>-w</b> option that keeps the file descriptor open. See also last example below.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Get help:</dt> 
<dd>$ <b>spi-config -h</b></dd> 
<dt>Query current configuration:</dt> 
<dd>$ <b>spi-config --device=/dev/spidev0.0 -q</b></dd> 
<dt>Change clock frequency to 1 MHz:</dt> 
<dd>$ <b>spi-config --device=/dev/spidev0.0 --speed=1000000</b></dd> 
<dt>Set a configuration and keep the device open:</dt> 
<dd>$ <b>spi-config --wait --speed=1000000</b> &amp; PID=$!</dd> 
<dt>Close device previously open:</dt> 
<dd>$ <b>kill</b> $PID</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Christophe BLAESS &lt;http://www.blaess.fr/christophe&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Github home page: &lt;https://github.com/cpb-/spi-tools.git&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014 Christophe Blaess. <br/> Licensed under GPLv2 &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
