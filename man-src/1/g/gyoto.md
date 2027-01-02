---
title: "gyoto(1)"
name: "gyoto"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gyoto/"
description: "Gyoto – the General relativitY Orbit Tracer of Observatoire de Paris"
---

<p>Gyoto – the General relativitY Orbit Tracer of Observatoire de Paris</p> <h2>SYNOPSIS</h2>
<p>gyoto [--silent|--quiet|--verbose[=N]|--debug] [--no-sigfpe] [--help[=class]] [--version] [--list] [--ispec=i0:i1:di] [--jspec=j0:j1:dj] ([--imin=i0] [--imax=i1] [--di=di]) ([--jmin=j0] [--jmax=j1] [--dj=dj]) [--time=tobs] [--tmin=tmin] [--fov=angle] [--resolution=npix] [--distance=dist] [--paln=Omega] [--inclination=i] [--argument=theta] [--nthreads=nth] [--nprocesses=nworkers] [--plugins=pluglist] [--impact-coords[=fname.fits]] [--unit[=unit]] [--parameter=Path::Name[=value]] [--xmlwrite=output.xml] [--] input.xml output.fits</p><p>gyoto mk-video [options]</p><h2>DESCRIPTION</h2>
<p>Gyoto is a framework for computing geodesics in curved space-times. The <b>gyoto</b> utility program uses this framework to compute images of astronomical objects in the vicinity of compact objects (e.g. black-holes). Such images are distorted by strong gravitational lensing.</p>
<p>In the first form, <b>gyoto</b> takes a scenery description in XML format (<i>input.xml</i>), computes this scenery using relativistic ray-tracing, and saves the result in FITS format.</p>
<p>In the second form, <b>gyoto</b> produces a movie. See <b>gyoto</b> <b>mk-video --help</b> for details. In particular, it can read a Scenery in XML format and a trajectory also in XML format (for instance produced with <b>gyotoy</b>(1), see below) and produce a movie as would be seen by an observer following this trajectory. The Gyoto plug-in <i>python</i> and the Python module <i>OpenCV-Python</i> must be installed. The Python flavor to use can be controlled through the GYOTO_PYTHON environment variable.</p>
<p>A companion program, <b>gyotoy</b>(1), can be used to interactively visualize a single geodesic in any Gyoto metric (the trajectory of a single photon or massive particle).</p>
<p>Ray-tracing can be very time consuming. It is possible to interrupt the process at any time by hitting ^C, which will save the already-computed part of the image before exiting the program. You can then compute the rest of the image later using the <b>--jmin</b> option.</p>
 <h2>OPTIONS</h2>
<p>The <b>gyoto</b> program accepts many options. Most have a long name (e.g. <b>--parameter</b>) and a short name (e.g. <b>-E</b>). When an option takes an argument, this argument must follow immediately the short option (e.g. <b>-E</b><i>Path::Name</i>) and be separated from the long option by exactly the character &quot;=&quot; (e.g. <b>--parameter</b>=<i>Path::Name</i>). Long options can be abbreviated as long as the abbreviation is unambiguous (e.g. <b>--par=</b><i>Path::Name</i>). Most options can appear several times and are processed in the order they appear in the command line. The two positional parameters (<i>input.xml</i> and <i>output.fits</i>) can appear anywhere in the command line, except if they start with a minus character (-) in which case they must appear last, after the option <b>--</b>.</p>
 <h3>Getting help</h3>
<dl> 
<dt><b>--help</b>[=<i>class</i>]</dt> 
 
<dt><b>-h</b>[<i>class</i>]</dt> 
<dd>Without argument <i>class</i>, print help summary. Although not as verbose as this manual page, the output of <b>gyoto </b><i>-h</i> may be more complete and up to date. If <i>class</i> is specified, list and document the properties of <i>class</i> (e.g. &quot;Screen&quot;, &quot;Astrobj::Star&quot;). Then exit the program, unless <b>--list</b> below has only been specified.  </dd> 
<dt><b>--list</b></dt> 
 
<dt><b>-l</b></dt> 
<dd>Print list of currently registered Astrobj, Metric etc., then exit the program. This occurs after loading <i>input.xml</i> (if provided), so that any plug-in specified in the input file have already been loaded.  </dd> 
<dt><b>--version</b></dt> 
 
<dt><b>-V</b></dt> 
<dd>Print the Gyoto version, ABI compatibility version, copyright information and exit.  </dd>
</dl> <h3>Setting the verbosity level</h3>
<p>Those options are processed separately from the other and take effect early in the program execution.</p>
<dl> 
<dt><b>--silent</b></dt> 
 
<dt><b>-s</b></dt> 
<dd>No output.</dd> 
<dt><b>--quiet</b></dt> 
 
<dt><b>-q</b></dt> 
<dd>Minimal output.</dd> 
<dt><b>--verbose</b>[=<i>N</i>]</dt> 
 
<dt><b>-v</b>[<i>N</i>]</dt> 
<dd>Verbose mode. Verbosity level <i>N</i> may be specified.</dd> 
<dt><b>--debug</b></dt> 
 
<dt><b>-d</b></dt> 
<dd>Insanely verbose.</dd> 
<dt><b>--no-sigfpe</b></dt> 
<dd>Do not try to raise SIGFPE upon arithmetic exceptions. This option is meaningful only if fenv.h support is built in. Else this option is a no-op as SIGFPE is never raised.  </dd>
</dl> <h3>Loading plug-ins</h3>
<dl> 
<dt><b>--plugins</b>[=<i>[nofail:]plug1[,[nofail:]plug2][...]]</i></dt> 
 
<dt><b>-p</b><i>[[nofail:]plug1[,[nofail:]plug2][...]]</i></dt> 
<dd>Comma-separated list of Gyoto plugins to load. Overrides GYOTO_PLUGINS environment variable below. Only the last occurrence matters.</dd>
</dl> <h3>Selecting a region</h3>
<p>It is possible to ray-trace only part of the scenery by providing the pixel coordinates of the bottom-left (<i>i0</i>, <i>j0</i>) and top-right (<i>i1</i>, <i>j1</i>) corners of the region. The bottom-left pixel of the complete image has coordinates i=1 and j=1. The step in each direction (<i>di</i>, <i>dj</i>) can also be specified.</p>
<dl> 
<dt><b>--ispec</b>=<i>[i0]:[i1]:[di]</i></dt> 
 
<dt><b>-i</b><i>[i0]:[i1]:[di]</i></dt> 
 
<dt><b>--jspec</b>=<i>[j0]:[j1]:[dj]</i></dt> 
 
<dt><b>-j</b><i>[j0]:[j1]:[dj]</i></dt> 
<dd>Default values: <i>x0</i>: 1; <i>x1</i>: <i>npix</i> (see option <b>--resolution</b> below); <i>dx</i>: 1.</dd> 
<dt><b>--ispec</b>=<i>N</i></dt> 
 
<dt><b>-i</b><i>N</i></dt> 
 
<dt><b>--jspec</b>=<i>N</i></dt> 
 
<dt><b>-j</b><i>N</i></dt> 
<dd>Set both <i>x0</i> and <i>x1</i> to <i>N</i>.</dd>
</dl> <h3>Alternate region-selection options:</h3>
<p>Those options are still supported for backward compatibility. They are deprecated in favour of <b>--ispec</b> and <b>--jspec</b> above:</p>
<dl> 
<dt><b>--imin</b>=<i>i0</i></dt> 
<dd>Default value: 1.</dd> 
<dt><b>--imax</b>=<i>i1</i></dt> 
<dd>Default value: <i>npix</i> (see option <b>--resolution</b> below).</dd> 
<dt><b>--di</b>=<i>di</i></dt> 
<dd>Default value:1.</dd> 
<dt><b>--jmin</b>=<i>j0</i></dt> 
<dd>Default value: 1.</dd> 
<dt><b>--jmax</b>=<i>j1</i></dt> 
<dd>Default value: <i>npix</i> (see option <b>--resolution</b> below).</dd> 
<dt><b>--dj</b>=<i>dj</i></dt> 
<dd>Default value:1.  </dd>
</dl> <h3>Setting the camera position</h3>
<p>The following parameters are normally provided in the Screen section of <i>input.xml</i> but can be overridden on the command line for instance to make a movie (by calling <b>gyoto</b> for each movie frame, changing only the option <b>--time</b>).</p>
<dl> 
<dt><b>--time</b>=<i>tobs</i></dt> 
<dd>The observing time in geometrical units.</dd> 
<dt><b>--fov</b>=<i>angle</i></dt> 
<dd>The field-of-view of the camera, in radians.</dd> 
<dt><b>--resolution</b>=<i>npix</i></dt> 
 
<dt><b>-r</b><i>npix</i></dt> 
<dd>Number of rows and columns in the output image.</dd> 
<dt><b>--distance</b>=<i>dist</i></dt> 
<dd>(Coordinate) distance from the observer to the center of the coordinate system, in geometrical units.</dd> 
<dt><b>--paln</b>=<i>Omega</i></dt> 
<dd>Position angle of the line of nodes, in radians, East of North. The is the angle between the North direction and the line of nodes (see below).</dd> 
<dt><b>--inclination</b>=<i>i</i></dt> 
<dd>Angle between the plane of the sky and the equator of the coordinate system. The intersection of those two planes is the line of nodes.</dd> 
<dt><b>--argument</b>=<i>theta</i></dt> 
<dd>Angle in the equatorial plane between the line of nodes and one of the main axes of the coordinate system.  </dd>
</dl> <h3>Miscellaneous</h3>
<p>Unsorted option(s):</p>
<dl> 
<dt><b>--</b></dt> 
<dd>Ends option processing, in case either <i>input.xml</i> or <i>output.fits</i> starts with &quot;-&quot;.</dd> 
<dt><b>--nthreads</b>=<i>nth</i></dt> 
 
<dt><b>-T</b><i>nth</i></dt> 
<dd>Number of parallel threads to use. For instance, on a dual-core machine, <b>--nthreads</b>=2 should yield the fastest computation. This option is silently ignored if Gyoto was compiled without POSIX threads support. Note that the metric and object are replicated for each thread which can lead to a decrease in performance if either is memory-intensive. Setting this option to 0 is equivalent to setting it to 1.</dd> 
<dt><b>--nprocesses</b>=<i>nworkers</i></dt> 
 
<dt><b>-P</b><i>nworkers</i></dt> 
<dd>Number of MPI processes to spawn for parallel ray-tracing, in addition to the main gyoto process which remains for managing the computation. Ignored if gyoto was compiled without MPI support. <i>nworkers</i> is the number of workers spawned. The total number of processes is <i>nprocs</i>=<i>nworkers</i>+1. <b>-P</b>0 disables MPI multi-processing, while <b>-P</b>1 uses two processes: the manager and one worker. If <i>nworkers</i> is &gt;0, --nthreads is ignored. Note that the MPI environment usually needs to be set-up using some variant of <b><a href="/docs/linux/man/1-mpirun/">mpirun</a></b>(1). If <b>mpirun</b> starts several instances of <b>gyoto</b>, <i>nworkers</i> must be &gt;0, but its exact value is ignored as the set of processes used is exactly that launched by <b>mpirun</b>. In other words, Gyoto can be called in a number of ways that should be functionally equivalent:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>let <b>mpirun</b> launch <i>nprocs</i> instances of the <b>gyoto</b> executable:</dd>
<dd><b>mpirun</b> -np -P<i>nprocs</i> <b>gyoto</b> -P1 <i>input.xml</i> <i>output.fits</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd>let <b>mpirun</b> launch 1 instance of the <b>gyoto</b> executable, and Gyoto spawn <i>nworkers</i> worker processes:</dd>
<dd><b>mpirun</b> -np 1 <b>gyoto</b> -P<i>workers</i> <i>input.xml</i> <i>output.fits</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd>let <b>mpirun</b> launch 1 instance of the <b>gyoto</b> executable, and <i>nworkers</i> worker processes:</dd>
<dd><b>mpirun</b> -np 1 <b>gyoto</b> -P1 <i>input.xml</i> <i>output.fits</i> : \ <br/> -np <i>nworkers</i> <b>gyoto-mpi-worker.</b><i>version</i></dd> 
 
<dd>where <i>version</i> is the ABI compatibility version of <b>gyoto</b> (see <b>gyoto</b> --version).</dd></dl> <dl> 
<dt><b>--impact-coords</b>[=<i>impactcoords.fits</i>]</dt> 
<dd>In some circumstances, you may want to perform several computations in which the computed geodesics end up being exactly identical. This is the case for instance if you want to experiment changing the spectrum of a star or when making a movie of a rotating, optically thick disk. This option provides a mechanism to not recompute the geodesics in the most simple case:</dd>
</dl> <ul> <li>the Screen is always at the same position;</li> <li>the Metric is always exactly the same;</li> <li>the Astrobj is optically thick (no radiative transfer processing is necessary);</li> <li>the location and shape of the Astrobj is always the same.</li>
</ul> <dl> 
 
<dd>If <b>--impact-coords</b> is passed without specifying <i>impactcoords.fits</i>, the 8-coordinate vectors of the object and photon at impact point are saved for each point of the Screen. Missing data (no impact) are set to DBL_MAX. These data are saved as a supplementary image HDU in the FITS file which is identified by its EXTNAME: &quot;Gyoto Impact Coordinates&quot;. The FITS keyword &quot;HIERARCH Gyoto Observing Date&quot; of this HDU holds the observing date (in geometrical unit).</dd> 
 
<dd>If <i>impactcoords.fits</i> is specified, the above mentioned data are read back from this file. The ray-tracing is not performed, but the Gyoto::Astrobj::Generic::processHitQuantities() method is called directly, yielding the same result if the four conditions above are met. The observing date stored in the FITS keyword &quot;HIERARCH Gyoto Observing Date&quot; is compared to the date specified in the screen or using the <b>--time</b> option and the impact coordinates are shifted in time accordingly.</dd> 
 
<dd>It is also possible to set the two versions of this option at the same time:</dd>
<dd><b>--impact-coords</b>=<i>impactcoords.fits</i> <b>--impact-coords</b></dd></dl> <dl> 
 
<dd>In this case, the impact coordinates are read from <i>impactcoords.fits</i>, shifted in time, and saved in <i>output.fits</i>.</dd> 
<dt><b>--unit</b>[=<i>unit</i>]</dt> 
 
<dt><b>-u</b>[<i>unit</i>]</dt> 
<dd>Specify unit to use for allowing instances of <b>--parameter</b>, until next instance of <b>--unit</b>.</dd> 
<dt><b>--parameter</b>=<i>Path::Name</i>[=<i>value</i>]</dt> 
 
<dt><b>-E</b><i>Path::Name</i>[=<i>value</i>]</dt> 
<dd>Set arbitrary parameter by name. Parameters can be set in the Astrobj, Metric etc. using the <i>Path</i> componenent. For instance, <p>For instance, assuming the Astrobj in <i>star.xml</i> has a property named &quot;Radius&quot; that can be set in unit &quot;km&quot;, and a property named &quot;Spectrum&quot; which has a property named &quot;Temperature&quot;, we can set the radius, temperature and the quantities to compute (a property in the Scenery itself) with:</p> </dd>
</dl>
<p><b>gyoto</b> -EQuantities=Spectrum \
<br/> -ukm -EAstrobj::Radius=3 \
<br/> -u -EAstrobj::Spectrum::Temperature=1000 \
<br/> star.xml star.fits</p><p><b>gyoto</b> --parameter=Quantities=Spectrum \ <br/> --unit=km --parameter=Astrobj::Radius=3 \ <br/> --unit=&quot;&quot; --param=Astrobj::Spectrum::Temperature=1000 \ <br/> star.xml star.fits</p>
 

<dl> 
<dt><b>--xmlwrite</b>=<i>output.xml</i></dt> 
 
<dt><b>-X</b><i>output.xml</i></dt> 
<dd>Write back scenery to an XML file. The new file will contain additional default parameters and reflect the effect of <b>--(astrobj|metric|scenery|screen|spectrometer)-parameter</b> that appear before <b>--xmlwrite</b>. Can appear several times, e.g. to generate several XML files with different settings.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>input.xml</i></dt> 
<dd>A gyoto input file in XML format. Several examples are provided in the source doc/examples directory. Depending on how you installed <b>gyoto</b>, they may be installed on your system in a place such as <i>/usr/share/doc/libgyoto/examples/</i>. It goes beyond the scope of this manpage to document the XML file format supported by Gyoto, please refer to the library documentation which may be distributed by your package manager, can be compiled from the Gyoto source, and can be consulted online at <i>http://gyoto.obspm.fr/</i>.</dd> 
<dt><i>output.fits</i></dt> 
<dd>The output image in FITS format. <b>gyoto</b> will not overwrite <i>output.fits</i> unless it is prefixed with an (escaped) &quot;!&quot;: &quot;gyoto in.xml \!out.fits&quot;. This file may actually consist in a stack of images depending on the Gyoto Quantities and on the Spectrometer specified in <i>input.xml</i>. For further information on the FITS format, see <i>http://fits.gsfc.nasa.gov/</i>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>GYOTO_PLUGINS</dt> 
<dd>Gyoto astronomical objects and metrics are implemented in plug-ins. To use more (or less!) than the standard plug-ins, you may set the environment variable GYOTO_PLUGINS to a comma-separated list of plug-ins. <b>gyoto</b> will exit with an error status if unable to load a specified plug-in, unless it is prefixed with &quot;nofail:&quot; in GYOTO_PLUGINS. This environment variable is overridden by he <b>--plugins</b> command-line parameter. Default value: &quot;stdplug,nofail:lorene&quot;. Gyoto attempts to find plug-ins first by relying on the system's dynamic linker (so paths in e.g. LD_LIBRARY_PATH and ld.so.conf are searched first). If that fails, it looks in PREFIX/lib/gyoto/ and finally in PREFIX/lib/gyoto/SOVERS/ where PREFIX and SOVERS are two compile-time options. PREFIX usually is /usr/local or /usr. At the time of writing, SOVERS is 0.0.0.</dd> 
<dt>GYOTO_PYTHON</dt> 
<dd>The name of the Python plug-in to use for mk-video (typically either &quot;python3&quot; or a more specific version such as &quot;python3.12&quot;). By default several names are tried.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>gyoto</b> returns <b>0</b> upon success, <b>1</b> if unable to parse the command line or to interpret <i>input.xml</i>, and a CFITSIO error code if an error occurs when trying to open, write to, or close <i>output.fits</i>. Refer to the CFITSIO documentation for more details.</p> <h2>AUTHOR</h2>
<p>Thibaut Paumard &lt;thibaut.paumard@obspm.fr&gt; wrote this manual.</p> <h2>SEE ALSO</h2>
<p><b>gyotoy</b>(1)</p>
