---
title: "dcm2mnc(1)"
name: "dcm2mnc"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcm2mnc/"
description: "dcm2mnc – convert sets of DICOM files to one or more MINC format files."
---

<p>dcm2mnc – convert sets of DICOM files to one or more MINC format files.</p>
 <h2>SYNOPSIS</h2>
<p>dcm2mnc [&lt;options&gt;] &lt;input-list&gt; &lt;output-dir&gt;</p><p>dcm2mnc -help</p><h2>DESCRIPTION</h2>
<p>The <b>dcm2mnc</b> command is used to convert DICOM format files to MINC format.</p>
<p>DICOM (Digital Imaging and Communications in Medicine) format is used by many vendors of medical imaging equipment as a standard means of data interchange. The DICOM specification is extremely complex and includes protocols for data interchange and communications as well as the specifics of the data format. In most cases, tens or even hundreds of DICOM files must be combined to produce a single MINC file.</p>
<p>In normal operation, the <i>input-list</i> will consist of the names of one or more files or directories. The program scans all specified input files and directories and attempts to identify groups of files that should be combined into a single MINC file. Once these groups (or &quot;series&quot;) of DICOM files are identified, the program analyzes the data for each series and attempts to determine the correct geometry and ancillary information to be incorporated into the MINC file.</p>
<p>If all goes well, one or more MINC files will be created in one or more subdirectories created in the specified directory <i>output-dir</i>. These directories and files will be automatically named according to the patient's name, the acquisition date, acquisition time, series identifier, and modality.</p>
<p>For a variety of reasons, medical imaging manufacturers have chosen to implement a number of proprietary extensions to the DICOM format. This program attempts to be very general, but it does some extra checking for specific proprietary fields where useful or necessary. However, as device settings change and software is updated, the precise details of the DICOM output for a given device may shift. Different devices from the same manufacturer may produce substantially different DICOM output.</p>
 <h2>OPTIONS</h2>
<p>Note that options can be specified in abbreviated form (as long as they are unique) and can be given anywhere on the command line.</p>
 <h2>Output file options</h2>
<dl> 
<dt><b>-clobber</b></dt> 
<dd>Overwrite existing files. By default, <b>dcm2mnc</b> will not write over an existing file.  </dd> 
<dt><b>-anon</b></dt> 
<dd>Do not store the patient name in the MINC file. The string &quot;anonymous&quot; will be used instead. Note that all other identifying information will still be stored in the file.  </dd> 
<dt><b>-nosplitecho</b></dt> 
<dd>Do not split echoes into separate files. If multiple echoes are present in a series, they will all be stored in a single MINC file with a dimension named &quot;echo&quot;.  </dd> 
<dt><b>-splitdynamic</b></dt> 
<dd>Split dynamic scans into separate files. Normally dynamic scans are stored in a single MINC file with a &quot;time&quot; dimension. If this option is specified, each time slice will be saved in a separate file.  </dd> 
<dt><b>-fname</b><i> &lt;format-spec&gt;</i></dt> 
<dd>Set the format of the output file name. See FILENAMES section for details on this option.  </dd> 
<dt><b>-dname</b><i> &lt;format-spec&gt;</i></dt> 
<dd>Set the format of the output subdirectory name. See FILENAMES section for details on this option. Set this to the empty string to avoid creating a subdirectory.  </dd>
</dl> <h2>Siemens mosaic specific options</h2>
<p>These two options control the manner in which Siemens mosaic data is converted. Siemens scanners commonly represent fMRI data as a &quot;mosaic&quot; of subimages combined into a single large image. Normally these are in what we call &quot;ascending&quot; order, but if your functional image is not converted properly, you may need to specify one of these options. NOTE that the mosaic order is often not the same as the slice acquisition order.</p>

<dl> 
<dt><b>-descending</b></dt> 
<dd>The mosaic image is stored in descending order.</dd> 
<dt><b>-interleaved</b></dt> 
<dd>The mosaic image is stored in alternating (odd/even) order.  </dd>
</dl> <h2>Other options</h2>
<dl> 
<dt><b>-stdin</b></dt> 
<dd>This option tells <b>dcm2mnc</b> to read a list of input files from the standard input in addition to any files specified on the command line.  </dd> 
<dt><b>-cmd</b><i> &lt;string&gt;</i></dt> 
<dd>This option will apply the given command string to each output file after it is created. Can be used to run gzip or compress on each output file, for example.  </dd> 
<dt><b>-minmax</b></dt> 
<dd> <p>Use the values for the largest and smallest pixel value as stored in the DICOM file. This is useful especially with GE PET data, but may be needed to get a quantitatively accurate conversion with other manufacturers. If this option is not specified. .B dcm2mnc uses the full range of the datatype as specified by the number of bits stored per voxel (field # 0028,0101). When this option is specified, the 0028,0106 and 0028,0107 will be used to set the valid range of pixels.</p>  </dd> 
<dt><b>-list</b></dt> 
<dd>List files in series, but do not perform conversion. Sometimes useful for verifying the validity of a dataset, and for debugging problems with <b>dcm2mnc</b>.  </dd> 
<dt><b>-verbose</b></dt> 
<dd>Verbose operation. Prints a large amount of additional information about the program's operation. This information can probably only be interpreted by someone familiar with both this program and the DICOM standard.  </dd> 
<dt><b>-debug</b></dt> 
<dd>Extremely verbose operation. Prints a huge amount of additional information about the program's operation. This information can probably only be interpreted by someone familiar with both this program and the DICOM standard.  </dd> 
<dt><b>-usecoordinates</b></dt> 
<dd>This option requests that the conversion rely on the slice coordinates rather than the standard DICOM fields for slice thickness and spacing. It is useful if for some reason the standard DICOM fields for slice thickness and spacing are incorrect.  </dd> 
<dt><b>-opts</b><i> &lt;value&gt;</i></dt> 
<dd>This is a private option intended only for debugging purposes. Please avoid using it.  </dd>
</dl> <h2>Generic options for all commands</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and abort</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program and library versions and abort  </dd>
</dl> <h2>FILENAMES</h2>
<p>To avoid naming collisions when converting a large set of input DICOM files to a smaller set of MINC output files, <b>dcm2mnc</b> automatically generates the names of output files according to various parameters of the DICOM file information. The normal behavior is to place all of the output files in a subdirectory of the given output directory which has its name derived from the patient's name and the study date and time as follows:</p>
<p>patientname_yyyymmdd_hhmmss/</p>
<p>The individual files are named according to the patient name, study date and time, series identifier, and modality information as follows:</p>
<p>patientname_yyyymmdd_hhmmss_series_scan_modality.mnc</p>
<p>The optional scan information includes the echo number ('e&lt;n&gt;'), slice number ('sl&lt;n&gt;'), time series position ('d&lt;n&gt;'), phase number ('p&lt;n&gt;'), or chemical shift ('cs&lt;n&gt;').</p>
<p>The optional modality information consists of either the string &quot;_pet&quot; or &quot;_mri&quot;. No suffix is added for unrecognized modalities.</p>
<p>The <b>-fname</b> and <b>-dname</b> commands allow the user to override the standard file naming behavior by specifying alternative output directory and file formats. The arguments to these options are template strings that will be expanded to include information from the DICOM sequences in specified locations. Replacements are specified by a '%' character followed by a single alphabetic character, as follows:</p>
<p> <br/> %N - Name of patient <br/> %D - Date of scan <br/> %T - Time of scan <br/> %S - Study ID (typically 'yyyymmdd.hhmmss') <br/> %A - Acquisition or series ID <br/> %s - Optional slice label <br/> %e - Optional echo number <br/> %t - Optional dynamic scan number <br/> %p - Optional phase number <br/> %c - Optional chemical shift number <br/> %m - Optional modality</p>
<p>The default file name convention is therefore given by the format string:</p>
<p>%N_%D_%T_%A%s%e%t%p%c%m</p>
<p>and the default directory name is given by the format string:</p>
<p>%N_%D_%T</p>
<p>If you wish to avoid creating a subdirectory, you may do so by giving a zero-length string as the argument to the <b>-dname</b> option:</p>
<p>dcm2mnc -dname ´´ filenames...</p>

 <h2>AUTHORS</h2>
<p>Peter Neelin and Richard D. Hoge</p>
<p>Please direct all complaints and inquiries to Robert Vincent (bert@bic.mni.mcgill.ca)</p>
 <h2>BUGS</h2>
<p>Probably many. For best results, output files should be checked by a competent human to verify that the conversion was performed properly. DICOM is a very complex format, and it is difficult to anticipate all of the possible combinations of fields and values that may be encountered. If you have a problem, please contact the maintainer. It will be extremely useful if you can provide an example dataset that exhibits the problem you have discovered.</p>
 <h2>SEE ALSO</h2>
<p>For more information on DICOM, visit the NEMA (National Electrical Manufacturer's Association) website at <b>http://dicom.nema.org</b> and also see David Clunie's excellent website on medical image formats at <b>http://www.dclunie.com</b></p>
<p>Many manufacturers create &quot;DICOM Conformance Statements&quot; for each software release associated with their medical imaging products. These can be useful sources of information.</p>
 <h2>COPYRIGHTS</h2>
<p>Copyrights 1993-2005 by Peter Neelin for the Montreal Neurological Institute.</p>
