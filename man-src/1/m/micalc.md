---
title: "micalc(1)"
name: "micalc"
section: "1"
letter: "m"
url: "/docs/linux/man/1-micalc/"
description: "micalc – Performs basic mathematics with data sets"
---

<p>micalc – Performs basic mathematics with data sets</p> <h2>DESCRIPTION</h2>
<p>micalc: Performs basic mathematics with data sets</p>
<dl> 
 
<dd>File formats are automatically identified by their file extension. For binary operations with two input files, the protocol of the first input file will be used for the output file.</dd>
</dl>
<p>This program is part of odin 2.0.5 with configuration using_gcc debug gui(:5) standalone dl posix_threads libz gsl nifti vtk dicom png ismrmrd gdb</p> <h3>micalc can be used in one of the following modes:</h3>
<dl> 
 
<dd>Binary operation with data sets and/or scalar numbers:</dd> 
 
<dd>micalc [-if1 &lt;input-file1&gt; | <b>-in1</b> &lt;input-number1&gt;] <b>-op</b> &lt;operation(+,-,*,/,min,max,lcorr,kcorr)&gt; [-if2 &lt;input-file2&gt; | <b>-in2</b> &lt;input-number1&gt;] <b>-of</b> &lt;output-file&gt;</dd> 
 
<dd>Accumulation/reduction of one data set:</dd> 
 
<dd>micalc <b>-if</b> &lt;input-file&gt; <b>-op</b> &lt;operation(+,*,mean,median,stdev,min,max)&gt;</dd> 
 
<dd>Transformation (magnitude, logarithm, ...) of one data set:</dd> 
 
<dd>micalc <b>-if</b> &lt;input-file&gt; <b>-op</b> &lt;operation(abs,sqrt,log,exp,-,/,acos)&gt; <b>-of</b> &lt;output-file&gt;</dd> 
 
<dd>Statistics of one data set:</dd> 
 
<dd>micalc <b>-if</b> &lt;input-file&gt;</dd> 
 
<dd>[-mean &lt;time-mean-file&gt;] [-stdev &lt;time-stdev-file&gt;] [-fluct &lt;relative-time-stdev-file&gt;] [-tcourse &lt;average time course of all voxels&gt;] [-hist &lt;histogram&gt; <b>-histslots</b> &lt;numofslots&gt; [-histmin &lt;minval&gt;] [-histmax &lt;maxval&gt;] [-rightstairs] [-histfract] [-loghist] [-histslotmap &lt;file&gt;]] [-cog &lt;center-of-gravity-file&gt;]</dd>
</dl> <h3>Extra options:</h3>
<p><b>-mask</b> &lt;Binary mask file: voxels with zeroes are discarded&gt;</p> <h3>Protocol options (overrides parameters in input data):</h3>
<p><b>-aa</b>: azimuthal rotation angle [deg] (default=0.0)</p>
<p><b>-ah</b>: height rotation angle [deg] (default=0.0)</p>
<p><b>-ai</b>: inplane rotation angle [deg] (default=0.0)</p>
<p><b>-date</b>: Date of scan [yyyymmdd] (default=20211015)</p>
<p><b>-fp</b>: FOV in phase direction [mm] (default=220.0)</p>
<p><b>-fr</b>: FOV in read direction [mm] (default=220.0)</p>
<p><b>-fs</b>: FOV in slice direction [mm] (default=5.0)</p>
<p><b>-nr</b>: Number of consecutive measurements (default=1)</p>
<p><b>-nx</b>: Number of points in read direction (default=128)</p>
<p><b>-ny</b>: Number of points in phase direction (default=128)</p>
<p><b>-nz</b>: Number of points in slice direction (default=1)</p>
<p><b>-pbirth</b>: Patients date of birth [yyyymmdd] (default=00000000)</p>
<p><b>-pid</b>: Unique patient identifier (default=Unknown)</p>
<p><b>-pname</b>: Full patient name (default=Unknown)</p>
<p><b>-psex</b>: Patients sex (options=M F O , default=O)</p>
<p><b>-psize</b>: Patients size/height [mm] (default=2000.0)</p>
<p><b>-pweight</b>: Patients weight [kg] (default=50.0)</p>
<p><b>-rcname</b>: Name of receive coil (default=Unknown)</p>
<p><b>-scient</b>: Scientist Name (default=Unknown)</p>
<p><b>-sd</b>: Inter-slice distance (from center to center) [mm] (default=10.0)</p>
<p><b>-serd</b>: Series Description (default=Unknown)</p>
<p><b>-serno</b>: Series Number (default=1)</p>
<p><b>-st</b>: Slice thickness [mm] (default=5.0)</p>
<p><b>-stud</b>: Study Description (default=Unknown)</p>
<p><b>-tcname</b>: Name of transmit coil (default=Unknown)</p>
<p><b>-te</b>: Time-to-echo of the sequence [ms] (default=80.0)</p>
<p><b>-time</b>: Time of scan [hhmmss] (default=104600)</p>
<p><b>-tr</b>: Time between consecutive excitations [ms] (default=1000.0)</p> <h3>File read options (will be applied to input data before processing):</h3>
<p><b>-cplx</b>: Treat data as complex and extract the given component (options=none abs pha real imag , default=none)</p>
<p><b>-ds</b>: Dataset index to extract if multiple datasets are read</p>
<p><b>-filter</b>: Read only those datasets which protocol parameter 'key' contains the string 'value' (given in the format 'key=value')</p>
<p><b>-fmap</b>: For reduced memory usage, keep filemapping after reading (raw) data, but writing into the array will result in a crash</p>
<p><b>-framesplit</b>: Force splitting frames with different acquisition times into separate protocol-data pairs</p>
<p><b>-ldr</b>: If multiple LDR (labeled data record) arrays are present, select this</p>
<p><b>-rdialect</b>: Read data using given dialect of the format (default is no dialect)</p>
<p><b>-rf</b>: Read format, use it to override file extension (options=autodetect 3db analyze asc coi dat dcm double float gz h5 hdr idx ima interfile jdx mag mhd nii ph png pos pro reg s16bit s32bit s8bit smp u16bit u32bit u8bit vtk xml xpro , default=autodetect)</p>
<p><b>-skip</b>: Skip this amount of bytes before reading the raw data (default=0)</p> <h3>File write options (will be applied to output data after processing):</h3>
<p><b>-append</b>: Append to existing file, only for raw data</p>
<p><b>-fnamepar</b>: Space-separated list of protocol parameters to include when creating unique file names</p>
<p><b>-noscale</b>: Do not rescale values when storing integers</p>
<p><b>-split</b>: Force splitting of protocol-data pairs into separate files.</p>
<p><b>-type</b>: Image representation type (options=automatic float double s32bit u32bit s16bit u16bit s8bit u8bit , default=automatic)</p>
<p><b>-wdialect</b>: Write data using given dialect of the format (default is no dialect)</p>
<p><b>-wf</b>: Write format, use it to override file extension (options=autodetect 3db analyze asc coi dat dcm double float gz h5 hdr idx ima interfile jdx mag mhd nii ph png pos pro reg s16bit s32bit s8bit smp u16bit u32bit u8bit vtk xml xpro , default=autodetect)</p>
<p><b>-wp</b>: Store the protocol separately to this file.</p> <h3>Filters/processing applied to input file(s) and mask, applied in the order they appear on the command line:</h3>
<p><b>-align</b> &lt;filename,In-plane blowup factor (default=0)&gt; : Align data to the geometry (voxel locations) of an external file</p>
<p><b>-automask</b> &lt;skip leftmost slots (default=0),dump histogram,dump histogram fit&gt; : Create binary mask using automatic histogram-based threshold</p>
<p><b>-cluster</b> : Create clusters of non-zero adjacent/next-neighbours voxels, sorted by size</p>
<p><b>-convolve</b> &lt;convolution kernel (default=noFunction) (Gauss NoFilter Triangle Hann Hamming CosSq Blackman BlackmanNuttall Exp ),full-width-at-half-maximum of kernel [mm] (default=0.0)&gt; : Convolution in spatial dimensions</p>
<p><b>-detrend</b> &lt;Number of low frequency components to be removed (default=5),Zero mean of resulting timecourse (default=No)&gt; : Remove slow drift over time</p>
<p><b>-dilate</b> &lt;radius of kernel [mm] (default=0.0)&gt; : dilate image using spherical kernel as structuring element</p>
<p><b>-edit</b> &lt;string in the format (timerange,slicerange,phaserange,readrange),value (default=0.0)&gt; : Edit voxel values with range specified as single position, or 'all', or explicit range, optionally with increment (e.g. 1-10:3)</p>
<p><b>-erode</b> &lt;radius of kernel [mm] (default=0.0)&gt; : erode image using spherical kernel as structuring element</p>
<p><b>-genmask</b> &lt;lower threshold (default=0.0),upper threshold (default=0.0)&gt; : Create binary mask including all voxels with value in given range</p>
<p><b>-inv</b> : Invert image values, i.e. lowest to highest and vice versa</p>
<p><b>-isotrop</b> &lt;voxelsize [mm] (default=0.0)&gt; : make image voxels isotrop through interpolation (image geometry will not change), set to zero for minimum extent</p>
<p><b>-lowpass</b> &lt;Cut-off frequency [Hz] (default=0.0)&gt; : Lowpass filtering</p>
<p><b>-max</b> &lt;Maximum value (default=0.0)&gt; : Clip all values above maximum value</p>
<p><b>-maxip</b> &lt;direction (time slice phase read none )&gt; : Perform maximum intensity projection over given direction</p>
<p><b>-merge</b> : Merge datasets into a single dataset by expanding the time dimension</p>
<p><b>-min</b> &lt;Minimum value (default=0.0)&gt; : Clip all values below minimum value</p>
<p><b>-minip</b> &lt;direction (time slice phase read none )&gt; : Perform minimum intensity projection over given direction</p>
<p><b>-noNaN</b> &lt;Replacement value (default=0.0)&gt; : Replaces every NaN by the given value</p>
<p><b>-nonzeromask</b> : Create binary mask including all voxels with non-zero value</p>
<p><b>-pflip</b> : Flip data in phase direction</p>
<p><b>-prange</b> &lt;single position, or 'all', or explicit range, optionally with increment (e.g. 1-10:3)&gt; : Select range in phase direction</p>
<p><b>-proj</b> &lt;direction (time slice phase read none )&gt; : Perform mean projection over given direction</p>
<p><b>-quantilmask</b> &lt;quantil (default=0.0)&gt; : Create binary mask including all voxels above the given fractional threshold</p>
<p><b>-resample</b> &lt;new size (default=0)&gt; : Temporal resize of image data</p>
<p><b>-resize</b> &lt;slice-size (default=0),phase-size (default=0),read-size (default=0)&gt; : Spatial resize of image data</p>
<p><b>-reslice</b> &lt;requested orientation (default=coronal) (sagittal coronal axial )&gt; : reslices the image to a given orientation</p>
<p><b>-rflip</b> : Flip data in read direction</p>
<p><b>-rot</b> &lt;angle [deg] (default=0.0),kernel size [pixel] (default=1.41421)&gt; : In-plane rotation</p>
<p><b>-rrange</b> &lt;single position, or 'all', or explicit range, optionally with increment (e.g. 1-10:3)&gt; : Select range in read direction</p>
<p><b>-scale</b> &lt;Slope (default=1.0),Offset (default=0.0)&gt; : Rescale image values</p>
<p><b>-sflip</b> : Flip data in slice direction</p>
<p><b>-shift</b> &lt;readDirection shift [pixel] (default=0.0),phaseDirection shift [pixel] (default=0.0),sliceDirection shift [pixel] (default=0.0)&gt; : Shift data spatially</p>
<p><b>-slicetime</b> &lt;space-separated list of slice indices in order of acquisition&gt; : Correct for different acquisition time points of slices</p>
<p><b>-spheremask</b> &lt;Position string in the format (slicepos,phasepos,readpos),radius [mm] (default=0.0)&gt; : Create binary spherical mask</p>
<p><b>-splice</b> &lt;dimension of the data to be spliced (time slice phase read none )&gt; : splices the image in the given direction</p>
<p><b>-srange</b> &lt;single position, or 'all', or explicit range, optionally with increment (e.g. 1-10:3)&gt; : Select range in slice direction</p>
<p><b>-sum</b> &lt;direction (time slice phase read none )&gt; : Perform sum projection over given direction</p>
<p><b>-swapdim</b> &lt;[rps][-],[rps][-],[rps][-]&gt; : swap/reflect/transpose dimensions by specifying a direction triple with optional reflection sign appended</p>
<p><b>-tile</b> &lt;columns (default=0)&gt; : Combine slices into a square 2D image</p>
<p><b>-trange</b> &lt;single position, or 'all', or explicit range, optionally with increment (e.g. 1-10:3)&gt; : Select range in time direction</p>
<p><b>-tshift</b> &lt;time shift [frames] (default=0.0)&gt; : Shift data in time</p>
<p><b>-typemax</b> &lt;Datatype&gt; : Clip all values above maximum of a specific datatype</p>
<p><b>-typemin</b> &lt;Datatype&gt; : Clip all values below minimum of a specific datatype</p>
<p><b>-usemask</b> &lt;filename&gt; : Create 1D dataset including all values within binary mask from file</p> <h3>Other options:</h3>
<p><b>-v</b> &lt;loglevel&gt; or &lt;component:loglevel&gt; for debugging/tracing all components or a single component, respectively. Possible values for loglevel are: 0(noLog), 1(errorLog), 2(warningLog), 3(infoLog), 4(significantDebug), 5(normalDebug), 6(verboseDebug).</p>
<p><b>-h</b>, <b>--help</b>, <b>-help</b>, <b>--version</b> : Print help text or version information</p> <h3>Supported file extensions(formats):</h3>
<dl> 
<dt>3db</dt> 
<dd>(Iris3D binary data)</dd> 
<dt>analyze</dt> 
<dd>(NIFTI/ANALYZE, dialects: fsl)</dd> 
<dt>asc</dt> 
<dd>(ASCII, dialects: tcourse)</dd> 
<dt>coi</dt> 
<dd>(JCAMP-DX data sets)</dd> 
<dt>dat</dt> 
<dd>(Matlab ascii 2D data matrix)</dd> 
<dt>dcm</dt> 
<dd>(DICOM, dialects: siemens)</dd> 
<dt>double</dt> 
<dd>(double raw data)</dd> 
<dt>float</dt> 
<dd>(float raw data)</dd> 
<dt>gz</dt> 
<dd>(GNU-Zip container for other formats)</dd> 
<dt>h5</dt> 
<dd>(ISMRMRD Image)</dd> 
<dt>hdr</dt> 
<dd>(Interfile, dialects: neurostat)</dd> 
<dt>hdr</dt> 
<dd>(NIFTI/ANALYZE, dialects: fsl)</dd> 
<dt>idx</dt> 
<dd>(3D-indices of non-zeroes in ASCII, dialects: addval)</dd> 
<dt>ima</dt> 
<dd>(DICOM, dialects: siemens)</dd> 
<dt>interfile</dt> 
<dd>(Interfile, dialects: neurostat)</dd> 
<dt>jdx</dt> 
<dd>(ODIN Image based on JCAMP-DX (Joint Committee on Atomic and Molecular Physical Data))</dd> 
<dt>mag</dt> 
<dd>(DICOM, dialects: siemens)</dd> 
<dt>mhd</dt> 
<dd>(MetaImage)</dd> 
<dt>nii</dt> 
<dd>(NIFTI/ANALYZE, dialects: fsl)</dd> 
<dt>ph</dt> 
<dd>(DICOM, dialects: siemens)</dd> 
<dt>png</dt> 
<dd>(Portable Network Graphics)</dd> 
<dt>pos</dt> 
<dd>(x-y positions of non-zeroes in ASCII)</dd> 
<dt>pro</dt> 
<dd>(ODIN protocols based on JCAMP-DX (Joint Committee on Atomic and Molecular Physical Data))</dd> 
<dt>reg</dt> 
<dd>(Ansoft HFSS ASCII)</dd> 
<dt>s16bit</dt> 
<dd>(signed 16 bit raw data)</dd> 
<dt>s32bit</dt> 
<dd>(signed 32 bit raw data)</dd> 
<dt>s8bit</dt> 
<dd>(signed 8 bit raw data)</dd> 
<dt>smp</dt> 
<dd>(JCAMP-DX data sets)</dd> 
<dt>u16bit</dt> 
<dd>(unsigned 16 bit raw data)</dd> 
<dt>u32bit</dt> 
<dd>(unsigned 32 bit raw data)</dd> 
<dt>u8bit</dt> 
<dd>(unsigned 8 bit raw data)</dd> 
<dt>vtk</dt> 
<dd>(Visualization Toolkit, vtkStructuredPoints)</dd> 
<dt>xml</dt> 
<dd>(ODIN Image based on XML (Extensible Markup Language))</dd> 
<dt>xpro</dt> 
<dd>(ODIN protocols based on XML (Extensible Markup Language))</dd>
</dl>
