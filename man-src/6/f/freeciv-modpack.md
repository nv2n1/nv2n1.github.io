---
title: "freeciv-modpack(6)"
name: "freeciv-modpack"
section: "6"
letter: "f"
url: "/docs/linux/man/6-freeciv-modpack/"
description: "freeciv-mp-gtk4, freeciv-mp-gtk3, freeciv-mp-qt, freeciv-mp-cli – Custom content installers for the Freeciv game"
---

<p>freeciv-mp-gtk4, freeciv-mp-gtk3, freeciv-mp-qt, freeciv-mp-cli – Custom content installers for the Freeciv game</p> <h2>SYNOPSIS</h2>
<pre><code>freeciv-mp-XXX [ -d|--debug level ] [ -h|--help ] [ -i|--install URL ] [ -L|--List URL ] [ -p|--prefix directory ] [ -v|--version ]</code></pre><h2>DESCRIPTION</h2>
<p>Freeciv is a free turn-based multiplayer strategy game, in which each player becomes the leader of a civilization, fighting to obtain the ultimate goal: To become the greatest civilization.</p>
<p>Players of Civilization II® by Microprose® should feel at home, since one aim of Freeciv is to have compatible rules.</p>
<p>Freeciv is maintained by an international team of coders and enthusiasts, and is easily one of the most fun and addictive network games out there!</p>
<p>This is the custom content installer program - see also <i>freeciv-server</i>(6) <i>freeciv-client</i>(6) .</p>
<p>This program allows users to select and download add-on content (&quot;modpacks&quot;) for Freeciv from the Internet, either from a list maintained by the Freeciv team, or by using a URL obtained by other means. It takes care of installing the files in the correct place under the user's home directory for this version of Freeciv; it does not install anything for system-wide use.</p>
<p><b>freeciv-mp-cli</b> is a version of the modpack installer usable from command line. By default it lists modpacks from the default list or from list specified with <i>--List</i>. One can then run it again by giving appropriate URL from the list for <i>--install</i> parameter.</p>
<p>This manual page only lists the command line arguments. For details regarding the operation of <b>freeciv-mp-XXX</b> see README.modpack_installer in the Freeciv distribution, and the documentation at <a href="https://www.freeciv.org/">the Freeciv website</a></p> <h2>OPTIONS</h2>
<p>All options have a short form (single hyphen and single letter) and a long form (double hyphen and a complete word); their effects are identical.</p>
<dl> 
<dt><b>-d <i>level</i>, --debug <i>level</i></b></dt> 
<dd>Sets the amount of debugging information to be logged. Acceptable values for the <i>level</i> are: <p><b>fatal</b> for fatal messages only.</p> <p><b>error</b> for fatal and error messages.</p> <p><b>warning</b> for fatal, error and warning messages</p> <p><b>normal</b> for fatal, error, warning and normal messages (default).</p> <p><b>verbose</b> for fatal, error, warning, normal, and verbose messages.</p>  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Prints a short summary of the command line options.</dd> 
<dt><b>-i <i>URL</i>, --install <i>URL</i></b></dt> 
<dd>Automatically install modpack from a given URL.</dd> 
<dt><b>-L <i>URL</i>, --List <i>URL</i></b></dt> 
<dd>Gets modpack list from given URL, rather than the standard location on the Freeciv team's servers.</dd> 
<dt><b>-p <i>directory</i>, --prefix <i>directory</i></b></dt> 
<dd>Installs modpacks under given directory hierarchy.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Prints the version number and exits.</dd>
</dl> <h2>FILES</h2>
<p><b>freeciv modpack installer</b> installs files to the following subdirectories of the user's home directory (or another directory specified with <i>--prefix</i>), as appropriate:</p>
<p>• <i>.freeciv/scenarios/</i></p>
<p>• <i>.freeciv/3.2/</i></p>
<p>The modpack installer maintains a record of installed modpack names and versions in these files:</p>
<p>• <i>.freeciv/scenarios/.control/mp.db</i></p>
<p>• <i>.freeciv/3.2/.control/mp.db</i></p>
<p>This information is used for display, and for deciding whether any new modpacks' dependencies are already satisfied. It is not used by the other Freeciv programs, and can fairly safely be removed if it gets out of sync with the actual state of installed modpacks. These are sqlite files whose format is subject to change.</p>
 <h2>ENVIRONMENT</h2>
<p><b>freeciv modpack installer</b> accepts these environment variables:</p>
<dl> 
<dt><b>HOME</b></dt> 
<dd>Specifies the user's home directory.</dd> 
<dt><b>http_proxy</b></dt> 
<dd>Set this variable accordingly when using a proxy.</dd> 
<dt><b>LANG</b> or <b>LANGUAGE</b></dt> 
<dd>Sets the language and locale on some platforms.</dd> 
<dt><b>LC_ALL</b> or <b>LC_CTYPE</b></dt> 
<dd>Similar to LANG (see documentation for your system).</dd> 
<dt><b>USER</b></dt> 
<dd>Specifies the username of the current user.</dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs to <a href="https://redmine.freeciv.org/projects/freeciv">the Freeciv bug tracker</a> .</p>
 <h2>MORE INFO</h2>
<p>See the <a href="https://www.freeciv.org/">Freeciv homepage</a> .</p>
<p>Updates and new info is first posted there.</p> <h2>AUTHORS</h2>
<p>The Freeciv Team &lt;freeciv-dev AT freelists.org&gt;.</p>
 <h2>SEE ALSO</h2>
<p><i>freeciv-server</i>(6) <i>freeciv-client</i>(6)</p>
