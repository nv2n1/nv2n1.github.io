---

title: "ngspice(1)"
name: "ngspice"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ngspice/"
description: "ngspice – circuit simulator derived from SPICE3f5"
---

<p>ngspice – circuit simulator derived from SPICE3f5</p> <h2>SYNOPSIS</h2>
<pre><code>ngspice [options] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>This man page is just a small overview. The primary documentation of ngspice is in the ngspice User's Manual, which is available as a pdf or html file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b> or <b>--no-spiceinit</b></dt> 
<dd>Don't try to source the file &quot;.spiceinit&quot; upon startup. Normally ngspice tries to find the file in the current directory, and if it is not found then in the user's home directory.</dd> 
<dt><b>-t</b> <i>term</i> or <b>--term=</b><i>term</i></dt> 
<dd>The program is being run on a terminal with <b>mfb</b> name <i>term</i>.</dd> 
<dt><b>-b</b> or <b>--batch</b></dt> 
<dd>Run in batch mode. ngspice will read the standard input or the specified input file and do the simulation. Note that if the standard input is not a terminal, ngspice will default to batch mode, unless the -i flag is given.</dd> 
<dt><b>-s</b> or <b>--server</b></dt> 
<dd>Run in server mode. This is like batch mode, except that a temporary rawfile is used and then written to the standard output, preceded by a line with a single &quot;@&quot;, after the simulation is done. This mode is used by the ngspice daemon.</dd> 
<dt><b>-i</b> or <b>--interactive</b></dt> 
<dd>Run in interactive mode. This is useful if the standard input is not a terminal but interactive mode is desired. Command completion is not available unless the standard input is a terminal, however.</dd> 
<dt><b>-r</b> <i>rawfile</i> or <b>--rawfile=</b><i>file</i></dt> 
<dd>Use <i>rawfile</i> as the default file into which the results of the simulation are saved.</dd> 
<dt><b>-c</b> <i>circuitfile</i> or <b>--circuitfile=</b><i>circuitfile</i></dt> 
<dd>Use <i>circuitfile</i> as the default input deck.</dd> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Display a verbose help on the arguments available to the program.</dd> 
<dt><b>-v</b> or <b>--version</b></dt> 
<dd>Display a version number and copyright information of the program.</dd> 
<dt><b>-a</b> or <b>--autorun</b></dt> 
<dd>FIXME</dd> 
<dt><b>-o</b> <i>outfile</i> or <b>--output=</b><i>outfile</i></dt> 
<dd>All logs generated during a batch run (<b>-b</b>) will be saved in <i>outfile</i>.</dd> 
<dt><b>-p</b> or <b>--pipe</b></dt> 
<dd>Allow a program (e.g., xcircuit) to act as a GUI frontend for ngspice through a pipe. Thus ngspice will assume that the pipe is a tty and allows one to run in interactive mode.</dd>
</dl>
<p>Further arguments are taken to be SPICE input decks, which are read and saved. (If batch mode is requested then they are run immediately.)</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SPICE_LIB_DIR</b></dt> 
 
<dt><b>SPICE_EXEC_DIR</b></dt> 
 
<dt><b>SPICE_HOST</b></dt> 
 
<dt><b>SPICE_BUGADDR</b></dt> 
 
<dt><b>SPICE_EDITOR</b></dt> 
 
<dt><b>SPICE_ASCIIRAWFILE</b> default <i>0</i></dt> 
<dd>Format of the rawfile. <i>0</i> for binary, and <i>1</i> for ascii.</dd> 
<dt><b>SPICE_NEWS</b> default <i>$SPICE_LIB_DIR/news</i></dt> 
<dd>A file which is copied verbatim to stdout when ngspice starts in interactive mode.</dd> 
<dt><b>SPICE_MFBCAP</b> default <i>$SPICE_LIB_DIR/mfbcap</i></dt> 
 
<dt><b>SPICE_HELP_DIR</b> default <i>$SPICE_LIB_DIR/helpdir</i></dt> 
 
<dt><b>SPICE_SCRIPTS</b> default <i>$SPICE_LIB_DIR/scripts</i></dt> 
<dd>In this directory the <i>spinit</i> file will be searched.</dd> 
<dt><b>SPICE_PATH</b> default <i>$SPICE_EXEC_DIR/ngspice</i></dt> 

</dl>
<p>various undocumented ngspice centric environment variables :</p>
<dl> 
<dt><b>NGSPICE_MEAS_PRECISION</b></dt> 
 
<dt><b>SPICE_NO_DATASEG_CHECK</b></dt> 

</dl>
<p>Common environment variables :</p>
<dl> 
<dt><b>TERM</b> <b>LINES</b> <b>COLS</b> <b>DISPLAY</b> <b>HOME</b> <b>PATH</b> <b>EDITOR</b> <b>SHELL</b></dt> 
 
<dt><b>POSIXLY_CORRECT</b></dt> 

</dl> <h2>FILES</h2>
<dl> 
<dt><i>$SPICE_LIB_DIR/scripts/spinit</i></dt> 
<dd>The System's Initialisation File.</dd> 
<dt><i>.spiceinit</i> or <i>$HOME/.spiceinit</i></dt> 
<dd>The User's Initialisation File.</dd>
</dl> <h2>SEE ALSO</h2>
<p>sconvert(1), <a href="/docs/linux/man/1-ngnutmeg/">ngnutmeg</a>(1), mfb(3), writedata(3), and <br/> ngspice User's Manual at <b>http://ngspice.sourceforge.net/docs.html</b></p> <h2>BUGS</h2>
<p>Please report bugs to the ngspice project via <br/> <b>http://ngspice.sourceforge.net/bugrep.html</b></p> <h2>AUTHORS</h2>
<p><b>spice3</b>: Tom Quarles (quarles@cad.berkeley.edu) <br/> <b>nutmeg</b>: User interface: Wayne Christopher (faustus@cad.berkeley.edu) <br/> <b>ngspice</b>: various authors (see <b>https://sourceforge.net/projects/ngspice/</b>)</p>
