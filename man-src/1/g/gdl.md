---

title: "gdl(1)"
name: "gdl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdl/"
description: "gdl – GNU Data Language incremental compiler"
---

<p>gdl – GNU Data Language incremental compiler</p> <h2>SYNOPSIS</h2>
<pre><code>gdl [--help] [-h] [--version] [-v] [-V] [[-]-quiet] [-q] [ -arg value ] [ -args ... ] [ -e statement ] [ -pref=/path/to/preferenceFile ] [ batch_file ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdl</b> is an incremental compiler for the GNU Data Language (GDL). GDL is being developed with the aim of providing an open-source drop-in replacement for Interactive Data Language (IDL) (RSI then ITTVIS then Exelis and now Harris Geospatial Solutions, Inc.). It is also partially compatible with Visual Numerics (VN) PV-WAVE. IDL and PV-WAVE are registered trademarks of L3Harris and VN, respectively. GDL and its library routines are designed as a tool for numerical data analysis and visualisation. GDL is dynamically typed, vectorized and has object-oriented programming capabilities. The library routines handle numerical calculations, data visualisation, signal/image processing, file input/output (incl. graphical and scientific data formats such as TIFF, PNG, netCDF, HDF etc) and interaction with host OS.</p>
<p>For a list of resources on GDL/IDL/PV-WAVE syntax and library routines, see references in GDL v1.0 JOSS paper: https://doi.org/10.21105/joss.04633</p>
<p>GDL mailing list is maintained at: https://sympa.obspm.fr/wws/info/gdl-announces</p>
<p>A vast part of GDL library routines is implemented using open-source libraries including GSL, plPlot, and optionally: readline, FFTW, Eigen3, ImageMagick, netCDF, HDF4, HDF5, PROJ, UDUNITS-2, libps and others.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help (or -h)</b></dt> 
<dd>Show summary of options</dd> 
<dt><b>--version (or -v, -V)</b></dt> 
<dd>Show version of program</dd> 
<dt><b>--quiet (or -quiet, -q)</b></dt> 
<dd>Suppress welcome messages</dd> 
<dt><b>-arg value</b></dt> 
<dd>Tells COMMAND_LINE_ARGS() to report the following argument (may be specified more than once)</dd> 
<dt><b>-args ...</b></dt> 
<dd>Tells COMMAND_LINE_ARGS() to report all following arguments</dd> 
<dt><b>-e statement</b></dt> 
<dd>Execute given statement and exit (last occurrence taken into account only, executed after startup file, may not be specified together with batch files)</dd> 
<dt><b>-pref=/path/to/PreferenceFile</b></dt> 
<dd>(only partially working now) setting using external text file few variables including default preferences (e.g. X11 Windows Size)</dd> 
<dt><b>--fakerelease version</b></dt> 
<dd>setting !VERSION.RELEASE to that value. !VERSION.RELEASE is often tested by procedures to decide whether some function or option should be used. It is sometimes possible to use this option to fool a procedure that request a specific value of !VERSION.RELEASE (e.g. atv.pro)</dd> 
<dt><b>--fussy</b></dt> 
<dd>signals that all used procedures will adhere with modern IDL, where &quot;()&quot; are for functions and &quot;[]&quot; are for arrays. This speeds up (sometimes terribly) compilation but choke on every use of &quot;()&quot; with arrays. Conversion of procedures to modern IDL can be done with D. Landsman's idlv4_to_v5 procedure. Use environment variable &quot;GDL_IS_FUSSY&quot; to set up permanently this feature. <p>Incidentally &quot;being fussy&quot; can help find all places in a procedure that need to be corrected to have it in the modern IDL format.</p> </dd> 
<dt><b>--silent</b></dt> 
<dd>Supresses some messages (mainly &quot;Compiled Module XXX&quot; .)</dd> 
<dt><b>--sloppy</b></dt> 
<dd>inverse of fussy above. Sets the traditional (default) compiling option where &quot;()&quot; can be used both with functions and arrays. Needed to counteract temporarily the effect of the environment variable &quot;GDL_IS_FUSSY&quot;.</dd> 
<dt><b>--smart-tpool</b></dt> 
<dd>switch to a mode where the number of threads is adaptive (experimental). Should enable better perfs on many core machines.</dd> 
<dt><b>--use-wx</b></dt> 
<dd>Tells GDL to use WxWidgets graphics instead of X11 or Windows. (nicer plots). Also enabled by setting the environment variable GDL_USE_WX to a non-null value.</dd> 
<dt><b>--no-use-wx</b></dt> 
<dd>Tells GDL no to use WxWidgets graphics, even if env. var. &quot;GDL_USE_WX&quot; is set.</dd> 
<dt><b>--no-dSFMT</b></dt> 
<dd>Tells GDL not to use double precision SIMD oriented Fast Mersenne Twister(dSFMT) for random values. Also disabled by setting the environment variable GDL_NO_DSFMT to a non-null value. <p>With dSFMT, although the Mersenne Twister algorithm is the same as in modern IDL, the values are computed in parallel (hence a speed gain) but the output order is not the same as IDL. Also, the seed is different. Theses differences should not be a problem as it is discouraged to interfere with seed values.</p>  <p>The -demo, -em, -novm, -queue, -rt, -ulicense and -vm options are ignored for compatibility with IDL.</p> </dd> 
<dt>A list of batch files to be executed before entering the interactive</dt> 
<dd>mode (but after executing a startup file, if specified) may be given when not using the -e option.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>$DATADIR/gnudatalanguage/lib/*.pro</b></dt> 
<dd>Library routines implemented in GDL. $DATADIR is specified during compilation and usually translates to /usr/share, /usr/local/share or alike. GDL includes this directory in its search path unless GDL_PATH or IDL_PATH env. variables are set (see below).</dd> 
<dt><b>$HOME/.gdl/history</b></dt> 
<dd>A file used for storing the history of commands issued in the interactive mode (if GDL compiled within ReadLine)</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables have special meaning to <b>gdl</b>. The <b>GDL_*</b> variant, if defined, takes precedence over any corresponding <b>IDL_*</b> variant.</p>
<dl> 
<dt><b>GDL_PATH, IDL_PATH</b></dt> 
<dd>The GDL command (script) search path.</dd> 
<dt><b>GDL_STARTUP, IDL_STARTUP</b></dt> 
<dd>A file of commands to be executed on startup.</dd> 
<dt><b>GDL_TMPDIR, IDL_TMPDIR</b></dt> 
<dd>A directory in which temporary files may be created.</dd> 
<dt><b>HOME, SHELL</b></dt> 
<dd>Variables influencing shell invocations from within GDL (SPAWN procedure and the $ interpreter command). Value of HOME determines as well the location of the GDL history-file.</dd> 
<dt><b>PATH</b></dt> 
<dd>Determines search path when spawning child processes using the SPAWN procedure with the /NOSHELL keyword set.</dd> 
<dt><b>PYTHONPATH</b></dt> 
<dd>Influences behaviour of PYTHON procedure and PYTHON() function (available if GDL is compiled with support for calling Python code)</dd> 
<dt><b>GDL_MPI</b></dt> 
<dd>A message to be sent out using MPI_Send before initialization of the interpreter (available if GDL is compiled with support for MPI)</dd> 
<dt><b>DISPLAY, XENVIRONMENT</b></dt> 
<dd>Tell GDL how to connect to the X server</dd> 
<dt><b>LC_*</b></dt> 
<dd>The locale-related settings accessible via LOCALE_GET() (GDL always uses the C locale internally)</dd> 
<dt><b>GDL_GR_WIN_HEIGHT</b></dt> 
<dd>Sets the preference for the default height of a Windows(tm) graphic window</dd> 
<dt><b>GDL_GR_WIN_QSCREEN</b></dt> 
<dd>if set to true (1) this will prevent the use of the GDL_GR_WIN_HEIGHT and GDL_GR_WIN_WIDTH preferences and the default dimensions of graphic windows will be 1/4 of the screen dimensions</dd> 
<dt><b>GDL_GR_WIN_WIDTH</b></dt> 
<dd>Sets the preference for the default width of a Windows(tm) graphic window</dd> 
<dt><b>GDL_GR_X_HEIGHT</b></dt> 
<dd>Sets the preference for the default height of an X11 graphic window</dd> 
<dt><b>GDL_GR_X_QSCREEN</b></dt> 
<dd>if set to true (1) this will prevent the use of the GDL_GR_X_HEIGHT and GDL_GR_X_WIDTH preferences and the default dimensions of graphic windows will be 1/4 of the screen dimensions</dd> 
<dt><b>GDL_GR_X_WIDTH</b></dt> 
<dd>Sets the preference for the default width of an X11 graphic window</dd> 
<dt><b>GDL_WX_BACKEND</b></dt> 
<dd>can be set to [0,1,2] which will select, respectively, the back-ends 0,1 or 2 of plplot's old wxWidgets driver (plplot versions &lt; 5.10). Back-end 2 has anti-aliasing enabled.</dd> 
<dt><b>GDL_MAPS_DIR</b></dt> 
<dd>If not automatically found, tells GDL where the maps files (coasts rivers, etc, used by MAPS_CONTINENTS) are located. These are in Shapefile format and newer versions can possibly be present on naturalearthdata.com</dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs, comments, patches or feature requests at https://github.com/gnudatalanguage/gdl/</p> <h2>AUTHOR</h2>
<p>The primary author of GDL is Marc Schellens &lt;m_schellens@users.sourceforge.net&gt;. A list of contributors is available in the AUTHORS file shipped with GDL, and on the project website (see above).</p>
<p>The original version of this manual page was written by Sergio Gelato &lt;Sergio.Gelato@astro.su.se&gt;. It is currently a part of the GDL package, and is maintained by the GDL Team.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-netcdf/">netcdf</a>(3), <a href="/docs/linux/man/1-hdf/">hdf</a>(1), <a href="/docs/linux/man/3-gsl/">gsl</a>(3), eigen3, plplot, fftw</p>
