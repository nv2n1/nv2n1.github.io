---

title: "cinnamon-settings(1)"
name: "cinnamon-settings"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cinnamon-settings/"
description: "cinnamon-settings – Configuration panel for cinnamon"
---

<p>cinnamon-settings – Configuration panel for cinnamon</p> <h2>SYNOPSIS</h2>
<pre><code>cinnamon-settings [-h]
cinnamon-settings MODULE [-t TAB]
cinnamon-settings applets|panel [-p PANEL]
cinnamon-settings applets|desklets|extensions|themes|actions [-t TAB]
cinnamon-settings applets|desklets|extensions|themes|actions -t download [-s SORT]</code></pre><h2>DESCRIPTION</h2>
<p><b>cinnamon-settings</b> runs the graphical user interface allowing to configure Cinnamon. Command line arguments can be used to open a specific module and even a tab within that module.</p>
<p>Run <b>cinnamon-settings --help</b> to see a list of modules. <br/> Run <b>cinnamon-settings MODULE --tab help</b> to see the available tabs for a particular module.</p>
 <h2>PANEL</h2>
<p>When the <b>applets</b> or <b>panel</b> module are specified, PANEL can specify the id of a specific panel operate on.</p>
 <h2>SORT</h2>
<dl> 
<dt>Possible choices are:</dt> 
<dd>- <b>name</b> or <b>0</b> <br/> - <b>score</b> or <b>1</b> (default value) <br/> - <b>date</b> or <b>2</b> <br/> - <b>installed</b> or <b>3</b> <br/> - <b>update</b> or <b>4</b> (upgradable Spices first, then acts as <b>date</b>)  </dd>
</dl> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a help text describing the supported command-line options, and then exit.</dd> 
<dt><b>-s</b> SORT, <b>--sort=</b>SORT</dt> 
<dd>Specific to the 'download' tab (see below) for <b>applets</b>, <b>desklets</b>, <b>extensions</b>, <b>themes</b> and <b>actions</b> modules.</dd> 
<dt><b>-t</b> TAB, <b>--tab=</b>TAB</dt> 
<dd>Select the tab to switch to in the module. Specifying <b>--tab=help</b> will print a module's available tab names then exit. Not all modules have multiple tabs.</dd> 
<dt><b>-p</b> PANEL, <b>--panel=</b>PANEL</dt> 
<dd>Select the panel ID to operate on. Only valid with the applets and panel modules.   </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>To open System Settings:</dt> 
<dd>$ <b>cinnamon-settings</b>  </dd> 
<dt>To add some applets on the second panel (if it exists):</dt> 
<dd>$ <b>cinnamon-settings applets --panel 2</b></dd> 
<dt>To open the download tab of the applets module:</dt> 
<dd>$ <b>cinnamon-settings applets --tab=download</b> <br/> or <br/> $ <b>cinnamon-settings applets -t 1</b>  </dd> 
<dt>To open the applets download tab and sort by 'name':</dt> 
<dd>$ <b>cinnamon-settings applets --tab=download --sort=name</b> <br/> or <br/> $ <b>cinnamon-settings applets -t 1 -s 0</b>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cinnamon-menu-editor/">cinnamon-menu-editor</a></b>(1)</p>
 <h2>CONTRIBUTORS</h2>
<p>Claude Clerc (claudiux) and Nicolas Bourdaud (nbourdau).</p>
