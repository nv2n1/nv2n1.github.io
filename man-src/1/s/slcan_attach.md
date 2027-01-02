---
title: "slcan_attach(1)"
name: "slcan_attach"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slcan_attach/"
description: "slcan_attach – manual page for slcan_attach 2023.03-1build1"
---

<p>slcan_attach – manual page for slcan_attach 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>slcan_attach [options] tty</code></pre><h2>DESCRIPTION</h2>
<p>./slcan_attach - userspace tool for serial line CAN interface driver SLCAN.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b></dt> 
<dd>(send open command 'O\r')</dd> 
<dt><b>-l</b></dt> 
<dd>(send listen only command 'L\r', overrides <b>-o</b>)</dd> 
<dt><b>-c</b></dt> 
<dd>(send close command 'C\r')</dd> 
<dt><b>-f</b></dt> 
<dd>(read status flags with 'F\r' to reset error states)</dd> 
<dt><b>-s</b> &lt;speed&gt;</dt> 
<dd>(set CAN speed 0..8)</dd> 
<dt><b>-b</b> &lt;btr&gt;</dt> 
<dd>(set bit time register value)</dd> 
<dt><b>-d</b></dt> 
<dd>(only detach line discipline)</dd> 
<dt><b>-w</b></dt> 
<dd>(attach - wait for keypress - detach)</dd> 
<dt><b>-n</b> &lt;name&gt;</dt> 
<dd>(assign created netdevice name)</dd> 
<dt>&lt;speed&gt;</dt> 
<dd>Bitrate</dd> 
<dt>0</dt> 
<dd>10 Kbit/s</dd> 
<dt>1</dt> 
<dd>20 Kbit/s</dd> 
<dt>2</dt> 
<dd>50 Kbit/s</dd> 
<dt>3</dt> 
<dd>100 Kbit/s</dd> 
<dt>4</dt> 
<dd>125 Kbit/s</dd> 
<dt>5</dt> 
<dd>250 Kbit/s</dd> 
<dt>6</dt> 
<dd>500 Kbit/s</dd> 
<dt>7</dt> 
<dd>800 Kbit/s</dd> 
<dt>8</dt> 
<dd>1000 Kbit/s</dd>
</dl> <h2>EXAMPLES</h2>
<p>slcan_attach -w -o -f -s6 -c /dev/ttyS1</p>
<p>slcan_attach /dev/ttyS1</p>
<p>slcan_attach -d /dev/ttyS1</p>
<p>slcan_attach -w -n can15 /dev/ttyS1</p>
