---
title: "Perlbal::Plugin::Palimg(3)"
name: "perlbal-plugin-palimg"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-plugin-palimg/"
description: "Perlbal::Plugin::Palimg – plugin that allows Perlbal to serve palette altered images"
---

<p>Perlbal::Plugin::Palimg – plugin that allows Perlbal to serve palette altered images</p> <h2>VERSION</h2>
<p>This documentation refers to &quot;Perlbal::Plugin::Palimg&quot; that ships with Perlbal 1.50</p> <h2>DESCRIPTION</h2>
<p>Palimg is a perlbal plugin that allows you to modify &quot;GIF&quot; and &quot;PNG&quot; on the fly. Put the images you want to be able to modify into the &quot;DOCROOT/palimg/&quot; directory. You modify them by adding &quot;/pSPEC&quot; to the end of the url, where SPEC is one of the below defined commands (gradient, tint, etc).</p> <h2>CONFIGURING PERLBAL</h2>
<p>To configure your Perlbal installation to use Palimg you'll need to &quot;LOAD&quot; the plugin then add a service parameter to a &quot;web_server&quot; service to activate it.</p>
<p>Example &quot;perlbal.conf&quot;:</p>

<pre>    LOAD palimg
    CREATE SERVICE palex
       SET listen         = ${ip:eth0}:80
       SET role           = web_server
       SET plugins        = palimg
       SET docroot        = /usr/share/doc/
       SET dirindexing    = 0
    ENABLE palex
</pre> <h2>GRADIENTS</h2>
<p>You can change the gradient of the image by adding &quot;/pg0011111164ffffff&quot; to the end of the url. 00 is the index where the gradient starts and 111111 is the color (in hex) of the beginning of the gradient. 64 is the index of the end of the gradient and &quot;ffffff&quot; is the color of the end of the gradient. Note that all colors specified in hex should be lowercase.</p>
<p>Example:</p>

<pre>        http://192.168.0.1/palimg/logo.gif/pg01aaaaaa99cccccc
</pre> <h2>TINTING</h2>
<p>You can tint the image by adding &quot;/pt000000aaaaaa&quot; to the end of the url. 000000 should be replaced with the color to tint towards. &quot;aaaaaa&quot; is optional and defines the &quot;dark&quot; tint color. Both colors should be specified as lowercase hex numbers.</p>
<p>Example:</p>

<pre>        http://192.168.0.1/palimg/logo.gif/pt1c1c1c22dba1
</pre> <h2>PALETTE REPLACEMENT</h2>
<p>You can specify a palette to replace the palette of the image. Do this by adding up to six sets of seven hex lowercase numbers prefixed with &quot;/p&quot; to the end of the URL.</p>
<p>Example:</p>

<pre>        http://192.168.0.1/palimg/logo.gif/p01234567890abcfffffffcccccccddddddd
</pre> <h2>BUGS AND LIMITATIONS</h2>
<p>There are no known bugs in this module.</p>
<p>Please report problems to the Perlbal mailing list, http://groups.google.com/group/perlbal</p>
<p>Patches are welcome.</p> <h2>AUTHORS</h2>
<p>Brad Fitzpatrick &lt;brad@danga.com&gt; Mark Smith &lt;junior@danga.com&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Artistic/GPLv2, at your choosing.</p>
<p>Copyright 2004, Danga Interactive Copyright 2005-2007, Six Apart Ltd</p>
