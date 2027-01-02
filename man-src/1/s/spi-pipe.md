---
title: "spi-pipe(1)"
name: "spi-pipe"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spi-pipe/"
description: "spi-pipe – full-duplex SPI communication tool."
---

<p>spi-pipe – full-duplex SPI communication tool.</p> <h2>SYNOPSIS</h2>
<pre><code>spi-pipe options...</code></pre><h2>DESCRIPTION</h2>
<p>This program allows full-duplex communications, sending data from its standard input to the SPI slave, and displaying on its standard output the data received from the SPI port.</p>
<dl> 
<dt><b>-d</b>, <b>--device</b>=<i>DEVICE</i></dt> 
<dd>use the given Linux spidev character device.</dd> 
<dt><b>-s</b>, <b>--speed</b>=<i>&lt;int&gt;</i></dt> 
<dd>set the target SPI speed for transfer.</dd> 
<dt><b>-b</b>, <b>--blocksize</b>=<i>&lt;int&gt;</i></dt> 
<dd>set the block size (in bytes) for transfer.</dd> 
<dt><b>-n</b>, <b>--number</b>=<i>&lt;int&gt;</i></dt> 
<dd>set the number of blocks to transmit (-1 for continuous transfert).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display the help screen and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>display the version number and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Get help:</dt> 
<dd>$ <b>spi-pipe -h</b></dd> 
<dt>Send and receive at the same time</dt> 
<dd>$ <i>command-1</i> | <b>spi-pipe --device=/dev/spidev0.0 </b> | <i>command-2</i> <br/> Note that <i>command-1</i>, <i>command-2</i> and <b>spi-pipe</b> run simultaneously in three different processes.</dd> 
<dt>Send data to the SPI link</dt> 
<dd>$ <i>command-1</i> | <b>spi-pipe --device=/dev/spidev0.0 </b></dd> 
<dt>Receive data from the SPI link</dt> 
<dd>$ <b>spi-pipe --device=/dev/spidev0.0 &lt; /dev/zero</b> | <i>command-2</i> <br/> You can also use <i>command-2 &lt; /dev/spidev0.0</i> but with <b>spi-pipe</b> you can control what is sent to the device (always `0` here).</dd> 
<dt>Read 40 blocks of 4 bytes from the SPI link</dt> 
<dd>$ <b>spi-pipe --device=/dev/spidev0.0 -b 4 -n 40 &lt; /dev/zero</b> | <i>command-2</i></dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Christophe BLAESS &lt;http://www.blaess.fr/christophe&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Github home page: &lt;https://github.com/cpb-/spi-tools.git&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014 Christophe Blaess. <br/> Licensed under GPLv2 &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
