---
title: "MAKEFLOPPIES(8)"
name: "makefloppies"
section: "8"
letter: "m"
url: "/docs/linux/man/8-makefloppies/"
description: "MAKEFLOPPIES – Creates the default floppy device nodes."
---

<p>MAKEFLOPPIES - Creates the default floppy device nodes.</p>

 <h2>Note</h2>
<p>This manpage has been automatically generated from fdutils's texinfo documentation. However, this process is only approximative, and some items, such as cross-references, footnotes and indices are lost in this translation process. Indeed, these items have no appropriate representation in the manpage format. Moreover, only the items specific to each command have been translated, and the general information about fdutils has been dropped in the manpage version. Thus I strongly advise you to use the original texinfo doc.</p>
<dl> 
<dt>*   </dt> 
<dd>To generate a printable copy from the texinfo doc, run the following commands:  <pre>
    ./configure; make dvi; dvips fdutils.dvi</pre>  </dd> 
<dt>*   </dt> 
<dd>To generate a HTML copy, run:  <pre>
    ./configure; make html</pre> <p>A pre-made HTML can be found at: `http://www.tux.org/pub/knaff/fdutils'</p> </dd> 
<dt>*   </dt> 
<dd>To generate an info copy (browsable using emacs' info mode), run:  <pre>
    ./configure; make info</pre>  </dd>
</dl>
<p>The texinfo doc looks most pretty when printed or as HTML. Indeed, in the info version certain examples are difficult to read due to the quoting conventions used in info.</p> <h2>Description</h2>
<pre>MAKEFLOPPIES [-tlvng] [<i>drives</i>]</pre>
<p>The MAKEFLOPPIES shell script creates the new floppy block device node. It uses the floppycontrol program to translate the minor device numbers into meaningful names. It also uses these names to decide whether to create a given block device file or not, depending on the type of the physical drive (for instance, for a 3 1/2 drive, the formats corresponding to a 5 1/4 drive are not created).</p>
<p>If you have more than two floppy drives, you need to tell the kernel the CMOS types of those additional drives using the floppy=<i>drive</i>,<i>type</i>,cmos lilo option.</p>
<p>If the <i>drives </i> parameter is given, only the device nodes for the listed drives are made. By default, all only the two first drives are tried.</p>
<p>MAKEFLOPPIES does not work if you redefine your default formats.</p>
<p><b>Caution</b>: MAKEFLOPPIES removes already existing floppy device nodes.</p> <h2>Options</h2>
<dl> 
<dt>-t </dt> 
<dd>Use the old naming convention for 3 1/2 devices (e.g. `fd0H720' instead of `fd0u720').</dd> 
<dt>-m </dt> 
<dd>Base the name for the created devices on the type of the media (e.g. `fd0h720' instead of `fd0u720').</dd> 
<dt>-l </dt> 
<dd>Local. Creates device nodes in the local directory, not /dev</dd> 
<dt>-v </dt> 
<dd>Verbose</dd> 
<dt>-n </dt> 
<dd>Dry run. (just report what would be done, do not do anything)</dd> 
<dt>-g </dt> 
<dd>Group. Allow read/write access to floppy devices only for group `floppy'</dd>
</dl> <h2>Bugs</h2>
<p>The MAKEFLOPPIES script does not work on redefined &quot;default&quot; formats, If you redefine default formats, you need to create the needed device nodes manually.</p> <h2>See Also</h2>
<p>Fdutils' texinfo doc</p>
