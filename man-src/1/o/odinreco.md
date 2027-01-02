---
title: "odinreco(1)"
name: "odinreco"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odinreco/"
description: "odinreco – Automatic reconstruction for ODIN sequences"
---

<p>odinreco – Automatic reconstruction for ODIN sequences</p> <h2>SYNOPSIS</h2>
<pre><code>odinreco [ options ] -r &lt;input-file-to-be-read&gt;</code></pre><h2>DESCRIPTION</h2>
<p>odinreco: Automatic reconstruction for ODIN sequences</p>
<p>odinreco provides a generic reconstruction for imaging sequences (spin-warp, EPI, RARE, ...). It retrieves the information about the acquired signal from the file 'recoInfo' which is stored on disk together with the raw data. The recoInfo file contains information about the k-space position of each acquisition windows (ADC). As output, odinreco generates a bunch of files with different image formats (depending on the option <b>-f</b> and third-party libraries available to ODIN). The filename of each file starts with the given output prefix. This program is part of odin 2.0.5 with configuration using_gcc debug gui(:5) standalone dl posix_threads libz gsl nifti vtk dicom png ismrmrd gdb</p> <h2>OPTIONS</h2>
<p><b>-bcw</b>: Correlation weighting of all blades against the mean of all blades (in image space)</p>
<p><b>-bf</b>: Filter function for blade phase correction (options=Gauss NoFilter Triangle Hann Hamming CosSq Blackman BlackmanNuttall Exp , default=NoFilter)</p>
<p><b>-bfw</b>: Width of the filter function used for blade phase correction.[0.0 (0%) ... 1.0 (100%) of blade width; <b>-1</b>.0 (100%) ... 0.0 (0%) of center width] (default=1.0)</p>
<p><b>-bkf</b>: Blade-keyhole filter function (and its arguments) (options=Gauss NoFilter Triangle Hann Hamming CosSq Blackman BlackmanNuttall Exp , default=CosSq)</p>
<p><b>-bkt</b>: Blade-keyhole transition width (fraction of oversampled k-space center) (default=0.20)</p>
<p><b>-bwf</b>: Window/Filter function for kspace weighting of each blade (options=Gauss NoFilter Triangle Hann Hamming CosSq Blackman BlackmanNuttall Exp , default=Triangle)</p>
<p><b>-bww</b>: Window/Filter width for kspace weighting of each blade (default=1.0)</p>
<p><b>-cp</b>: Use direct Fourier transform with conjugate-phase correction instead of gridding</p>
<p><b>-dce</b>: TE used for field drift calculations, if non-zero [ms] (default=0.0)</p>
<p><b>-dcs</b>: Index selection string in recipe used for drift correction (space separated list of 'dim=selection', e.g. te=2)</p>
<p><b>-dcw</b>: Store field drift to file with this prefix</p>
<p><b>-dd</b>: Disable field-drift correction</p>
<p><b>-df</b>: Output format (file extension) of dump files (default=nii)</p>
<p><b>-dg</b>: Disable GRAPPA interpolation</p>
<p><b>-dh</b>: Disable homodyne reconstruction</p>
<p><b>-dm</b>: Disable fieldmap-based multi-frequency reconstruction</p>
<p><b>-dp</b>: Prefix of dump files (default=./dump)</p>
<p><b>-ds</b>: Disable slice-time correction</p>
<p><b>-dt</b>: Disable template-based phase correction</p>
<p><b>-el</b>: Level relative to mean value of first echo for setting mask of exponential decay fit (default=0.50)</p>
<p><b>-f</b>: Space sepapared list of output formats (file extensions), possible formats are '3db analyze asc coi dat dcm double float gz h5 hdr idx ima interfile jdx mag mhd</p>
<p>nii ph png pos pro reg s16bit s32bit s8bit smp u16bit u32bit u8bit vtk xml xpro ' (default=nii)</p>
<p><b>-ff</b>: k-space filter function (and its arguments) (options=Gauss NoFilter Triangle Hann Hamming CosSq Blackman BlackmanNuttall Exp , default=NoFilter)</p>
<p><b>-fm</b>: Load fieldmap data from this file</p>
<p><b>-fp</b>: Filter plateau width (0=no plateau, 1=full plateau) (default=0.0)</p>
<p><b>-gd</b>: Fraction of k-psace points to discard in auto-calibration lines because of high residuals (default=0.0)</p>
<p><b>-gp</b>: Number of neigbouring measured k-space lines used for GRAPPA interpolation (default=2)</p>
<p><b>-gr</b>: Number of neigbours in read direction used for GRAPPA interpolation (default=5)</p>
<p><b>-gs</b>: Scale Factor for the grid used for gridding (default=1.0)</p>
<p><b>-gt</b>: Store GRAPPA template images</p>
<p><b>-ip</b>: Command line args for extra processing of final images (default=none)</p>
<p><b>-j</b>: Number of concurrent jobs(threads) in reco (default=16)</p>
<p><b>-kg1d</b>: Kernel function for 1d k-space gridding (options=Gauss NoFilter Triangle Hann Hamming CosSq Blackman BlackmanNuttall Exp , default=Gauss(0.36169))</p>
<p><b>-kg2d</b>: Kernel function for 2d k-space gridding (options=Gauss NoFilter Triangle Hann Hamming CosSq Blackman BlackmanNuttall Exp , default=Gauss(0.36169))</p>
<p><b>-kh</b>: Keyhole reconstruction, e.g. for PROPELLER</p>
<p><b>-ks</b>: Store k-space data</p>
<p><b>-kw1d</b>: Kernel width for 1d k-space gridding [Pixel] (default=4.24264)</p>
<p><b>-kw2d</b>: Kernel width for 2d k-space gridding [Pixel] (default=3.0)</p>
<p><b>-mf</b>: Maximum number of frequencies for multi-frequency reconstruction (default=256)</p>
<p><b>-mn</b>: In sliding-window maximum-intensity projection, use this number of neighbors in each direction (default=4)</p>
<p><b>-mr</b>: Maximum recursion of reconstruction when waiting for blackboard data, zero means no recursion (default=100)</p>
<p><b>-o</b>: Prefix of output files (default=./image)</p>
<p><b>-pc</b>: Combine phase of channels using a phase correction</p>
<p><b>-pe</b>: Exponent for magnitude weighting when calculating combined phase of all channels (default=0.0)</p>
<p><b>-pf</b>: File name of FIFO (named pipe) to obtain the raw data from</p>
<p><b>-pop</b>: Recipe for post processing of 3D volume after channel combining (default=null)</p>
<p><b>-prp</b>: Recipe for post processing of 3D volume before channel combining (default=null)</p>
<p><b>-pt</b>: Combine and store phase timecourse from all channels</p>
<p><b>-pz</b>: Pad missing raw data (of interrupted measurement) with zeroes</p>
<p><b>-qs</b>: Quality control: Check for spikes in data</p>
<p><b>-rd</b>: Dump signal data and its protocol to files with this prefix, do not reconstruct images</p>
<p><b>-rf</b>: Read reco recipe (pipeline layout) from this file</p>
<p><b>-rp</b>: Reco recipe (pipeline layout)</p>
<p><b>-s</b>: Select certain dimensions ranges (space separated list of 'dim=selection', e.g. slice=3)</p>
<p><b>-sc</b>: Store images from channels separately instead of combining them</p>
<p><b>-sp</b>: Store phase in addition to magnitude</p>
<p><b>-sw</b>: Sliding window reconstruction, e.g. for Spiral/PROPELLER</p>
<p><b>-t1f</b>: Use this type of T1 fit, can be one of 'simple', 'magnitude' (default=simple)</p>
<p><b>-t1l</b>: Level relative to mean value of first echo for setting mask of T1 fit (default=0.50)</p>
<p><b>-t1m</b>: Upper limit for T1 fit [ms] (default=3000.0)</p>
<p><b>-to</b>: Timeout for reco in seconds, 0=inifinite (default=0)</p>
<p><b>-type</b>: Image representation type (options=automatic float double s32bit u32bit s16bit u16bit s8bit u8bit , default=automatic)</p>
<p><b>-wdialect</b>: Write data using given dialect of the format (default is no dialect)</p>
<p><b>-wp</b>: Store the protocol separately to this file.</p>
<p><b>-zp</b>: Minimum size of final image in phase direction obtained zero filling (default=0)</p>
<p><b>-zr</b>: Minimum size of final image in read direction obtained zero filling (default=0)</p>
<p><b>-zs</b>: Minimum size of final image in slice direction obtained zero filling (default=0)</p>
<p><b>-v</b> &lt;loglevel&gt; or &lt;component:loglevel&gt; for debugging/tracing all components or a single component, respectively. Possible values for loglevel are: 0(noLog), 1(errorLog), 2(warningLog), 3(infoLog), 4(significantDebug), 5(normalDebug), 6(verboseDebug).</p>
<p><b>-h</b>, <b>--help</b>, <b>-help</b>, <b>--version</b> : Print help text or version information</p>
