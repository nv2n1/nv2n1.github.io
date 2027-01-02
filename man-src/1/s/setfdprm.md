---
title: "setfdprm(1)"
name: "setfdprm"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setfdprm/"
description: "setfdprm – sets user-provided floppy disk parameters"
---

<p>setfdprm - sets user-provided floppy disk parameters</p>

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
<pre>setfdprm [-p] <i>device</i> <i>media-description</i>

setfdprm [-c | -y | -n] <i>device</i>
</pre>
<p>setfdprm is a utility that can be used to load disk parameters into the auto-detecting floppy devices and &quot;fixed parameter&quot; floppy devices, to clear old parameter sets and to disable or enable diagnostic messages. These parameters are derived from a media-description, see section Media description for more details.</p>
<p>Without any options, setfdprm loads the <i>device</i> (for example `/dev/fd0' or `/dev/fd1') with a new parameter set with the <i>name</i> entry found in `/etc/mediaprm' (usually named 360/360, etc.). For autodetecting floppy devices, these parameters stay in effect until the media is changed. For &quot;fixed parameter&quot; devices, they stay in effect until they are changed again.</p>
<p>Setfdprm can also be used by the superuser to redefine the default formats.</p> <h2>Options</h2>
<dl> 
<dt>-p <i>device name</i> </dt> 
<dd>Permanently loads a new parameter set for the specified auto-configuring floppy device for the configuration with <i>name</i> in `/etc/mediaprm'. Alternatively, the parameters can be given directly from the command line.</dd> 
<dt>-c <i>device</i> </dt> 
<dd>Clears the parameter set of the specified auto-configuring floppy device.</dd> 
<dt>-y <i>device</i> </dt> 
<dd>Enables format detection messages for the specified auto-configuring floppy device.</dd> 
<dt>-n <i>device</i> </dt> 
<dd>Disables format detection messages for the specified auto-configuring floppy device.</dd>
</dl> <h2>Media description</h2>
<p>Please see the Media description section in the full fdutils documentation: <br/>
</p>
<dl> 
<dt>- Texinfo documentation (info fdutils)</dt> 
<dd></dd> 
<dt>- HTML documentation in /usr/share/doc/fdutils/Fdutils.html</dt> 
<dd></dd> 
<dt>- or DVI documentation in /usr/share/doc/fdutils/Fdutils.dvi.gz</dt> 

</dl> <h2>Bugs</h2>
<p>This documentation is grossly incomplete.</p> <h2>See Also</h2>
<p>Fdutils' texinfo doc</p>
