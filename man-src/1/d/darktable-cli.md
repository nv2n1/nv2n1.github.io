---

title: "darktable-cli(1)"
name: "darktable-cli"
section: "1"
letter: "d"
url: "/docs/linux/man/1-darktable-cli/"
description: "darktable-cli – a command line darktable variant"
---

<p>darktable-cli – a command line darktable variant</p> <h2>SYNOPSIS</h2>
<pre><code>    darktable-cli IMG_1234.{RAW,...} [&lt;xmp file&gt;] &lt;output file&gt; [options] [--core &lt;darktable options&gt;]</code></pre><p>Options:</p><pre><code>    --width &lt;max width&gt;
    --height &lt;max height&gt;
    --bpp &lt;bpp&gt;
    --hq &lt;0|1|false|true&gt;
    --upscale &lt;0|1|false|true&gt;
    --export_masks &lt;0|1|false|true&gt;
    --style &lt;style name&gt;
    --style-overwrite
    --apply-custom-presets &lt;0|1|false|true&gt;
    --verbose
    --help
    --version</code></pre><h2>DESCRIPTION</h2>
<p><b>darktable</b> is a digital photography workflow application for <b>Linux</b>, <b>Mac OS X</b> and several other <b>Unices</b>. It's described further in <b><a href="/docs/linux/man/1-darktable/">darktable</a></b>(1).</p>
<p><b>darktable-cli</b> is a command line variant to be used to export images given the raw file and the accompanying xmp file.</p> <h2>OPTIONS</h2>
<p>The user needs to supply an input filename and an output filename. All other parameters are optional.</p>
<dl> 
<dt><b>&lt;input file&gt;</b></dt> 
<dd>The name of the input file to export.</dd> 
<dt><b>&lt;xmp file&gt;</b></dt> 
<dd>The optional name of an XMP sidecar file containing the history stack data to be applied during export. If this option is not given darktable will search for an XMP file that belongs to the given input file.</dd> 
<dt><b>&lt;output file&gt;</b></dt> 
<dd>The name of the output file. darktable derives the export file format from the file extension. You can also use all the variables available in <b>darktable</b>'s export module in the output filename.</dd> 
<dt><b>--width &lt;max width&gt;</b></dt> 
<dd>This optional parameter allows one to limit the width of the exported image to that number of pixels.</dd> 
<dt><b>--height &lt;max height&gt;</b></dt> 
<dd>This optional parameter allows one to limit the height of the exported image to that number of pixels.</dd> 
<dt><b>--bpp &lt;bpp&gt;</b></dt> 
<dd>An optional parameter to define the bit depth of the exported image; allowed values depend on the file format. Currently this option is not yet functional. If you need to define the bit depth you need to use the following workaround:  <pre>    --core --conf plugins/imageio/format/&lt;FORMAT&gt;/bpp=&lt;VALUE&gt;
    </pre> <p>where <b>FORMAT</b> is the name of the selected output format, for example <b>png</b>.</p> </dd> 
<dt><b>--hq &lt;0|1|true|false&gt;</b></dt> 
<dd>A flag that defines whether to use high quality resampling during export. Defaults to true.</dd> 
<dt><b>--upscale &lt;0|1|true|false&gt;</b></dt> 
<dd>A flag that defines whether to allow upscaling during export. Defaults to false.</dd> 
<dt><b>--export_masks &lt;0|1|true|false&gt;</b></dt> 
<dd>A flag that defines whether masks used in the image will be stored as layers in the exported image (provided the format supports it). Defaults to false.</dd> 
<dt><b>--style &lt;style name&gt;</b></dt> 
<dd>Specify the name of a style to be applied during export. If a style is specified, the path to the darktable configuration directory must also be specified (i.e. --core --configdir ~/.config/darktable). Defaults to no style specified.</dd> 
<dt><b>--style-overwrite</b></dt> 
<dd>The specified style overwrites the history stack instead of being appended to it.</dd> 
<dt><b>--apply-custom-presets</b></dt> 
<dd>With this option you can decide if darktable loads its set of default parameters from <b>data.db</b> and applies them. Otherwise the defaults that ship with darktable are used. <p>Set this flag to false in order to run multiple instances.</p> </dd> 
<dt><b>--verbose</b></dt> 
<dd>Enables verbose output.</dd> 
<dt><b>--core &lt;darktable options&gt;</b></dt> 
<dd>All command line parameters following <b>--core</b> are passed to the darktable core and handled as standard parameters. See <b><a href="/docs/linux/man/1-darktable/">darktable</a></b>(1) for a detailed description of the options.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-darktable/">darktable</a></b>(1)</p> <h2>AUTHORS</h2>
<p>The principal developer of darktable is Johannes Hanika. The (hopefully) complete list of contributors to the project is:</p>
<p>* Developers: Pascal Obry Victor Forsiuk Hanno Schwalm Mario Zimmermann Ralf Brown Roman Lebedev Kofa Diederik ter Rahe Jeronimo Pellegrini Martin Straeten Bill Ferguson Miloš Komarčević Vladimir Tyrtov EdgarLux Marko Vertainen Matjaž Jeran Jonas Schäfer Hwanyong Lee bajdero</p>
<p>* Translators: Victor Forsiuk Pascal Obry Jeronimo Pellegrini Martin Straeten EdgarLux Marko Vertainen Matjaž Jeran Hwanyong Lee bajdero Besmir Godolja Elia Devito Kang-Wei Hsu Яна Тунгушпаева Báthory Péter Jan Šmucr Johan Schiff Reinder Mulder Ryo Shinozaki Tianhao Chai</p>
<p>* Sub-module rawspeed contributors (at least 1 commit): Miloš Komarčević Roman Lebedev Jonas Schäfer</p>
<p>* Sub-module integration contributors (at least 1 commit): Pascal Obry ralfbrown</p>
<p>* Sub-module lua-scripts contributors (at least 1 commit): wpferguson Bill Ferguson Michael Reiger Tasos Bakogiannis deekayhd Balázs Dura-Kovács sjjh</p>
<p>And all those of you that made previous releases possible</p>
<p>This man page was written by Richard Levitte &lt;richard@levitte.org&gt;. Additions were made by Tobias Ellinghaus &lt;me@houz.org&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p><b>Copyright (C)</b> 2009-2019 by Authors.</p>
<p><b>darktable</b> is free software; you can redistribute it and/or modify it under the terms of the GPL v3 or (at your option) any later version.</p>
