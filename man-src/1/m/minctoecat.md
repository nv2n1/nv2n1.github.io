---
title: "minctoecat(1)"
name: "minctoecat"
section: "1"
letter: "m"
url: "/docs/linux/man/1-minctoecat/"
description: "minctecat – convert a minc format file to an Ecat7 format file"
---

<p>minctecat – convert a minc format file to an Ecat7 format file</p> <h2>SYNOPSIS</h2>
<p>minctoecat [&lt;options&gt;] &lt;infile.mnc&gt; &lt;outfile.v&gt;</p><p>minctoecat [-help]</p><h2>DESCRIPTION</h2>
<p><i>minctoecat</i> will convert a 2D image, a 3D volumes or a 4D dynamic volumes written in minc file format to a 2D, 3D or 4D Ecat7 file. Whereas the Ecat7 format has been designed for PET volume issued by Ecat scanners (CTI/SIEMENS - Knoxville, TN, USA) it reads any minc volume type (static PET, dynamic PET, aMRI, fMRI, labels) natively delivered by any tomograph brand and transform it to a viable Ecat7 file in term of number of dimensions, dimension size, dimension step, orientation, spatial position, voxel values and voxel unit. Furthermore, it tries the best as it can to fill optional Ecat7 header fields from the available minc variables and attributes. By default, it extracts these additional information from common minc variables, namely: patient_variable, study_variable, acquisition_variable. In the case of volumes originally delivered by an Ecat PET scanners, then, other variable are generally available within the minc header: ecat_acquisition_variable, ecat_main and ecat_sub-header_variable. There, for a such minc volume, the conversion yields a Ecat7 volume almost identical to the original native volume in terms of header fields. The user can alter this behaviour using the ignore-list options (see the option section).</p> <h2>OPTIONS</h2>
<p>Note that options can be specified in abbreviated form (as long as they are unique) and can be given anywhere on the command line.</p> <h2>Command specific options</h2>
<dl> 
<dt><i>-ignore_patient_variable:</i> Ignore information from the minc patient variable (MIpatient).</dt> 
 
<dt><i>-ignore_study_variable:</i> Ignore information from the minc study variable (MIstudy).</dt> 
 
<dt><i>-ignore_acquisition_variable:</i> Ignore information from the minc acquisition variable (MIacquisition).</dt> 
 
<dt><i>-ignore_ecat_accquisition_variable:</i> Ignore information from the minc ecat acquisition variable (MIecat_acquisition).</dt> 
 
<dt><i>-ignore_ecat_main_variable:</i> Ignore information from the minc ecat-mainheader variable (MIecat-main).</dt> 
 
<dt><i>-ignore_ecat_subheader_variable:</i> Ignore information from the minc ecat-subheader variable (MIecat-subheader).</dt> 
 
<dt><i>-no_decay_corr_fctr:</i> do not regenerate the decay correction factors employed as part as the reconstruction of the original PET volume. The correction factors is a field in the ecat sub-headers which can be used by processing programs. By default, if the volume is a PET volume ,those factors are regenerated. This option has no interest in the case of non PET data.</dt> 
 
<dt><i>-label:</i> Treats voxel as integer values instead of floating point values. In this case, the scale factors and the calibration factors are both set to unity. This option is particularly useful when the input minc files is a volume of labels.</dt> 

</dl> <h2>General options</h2>
<dl> 
<dt><i>-help:</i> Print summary of command-line options and abort</dt> 
 
<dt><i>-version:</i> Print the program's version and abort</dt> 

</dl> <h2>KNOWN BUGS</h2>
<p>No bug listed so far :=)</p> <h2>SEE ALSO</h2>
<p>ecattominc(1), rawtominc(1), minctoraw(1), dicomtominc(1)</p> <h2>AUTHOR</h2>
<p>Anthonin Reilhac (anthonin.reilhac@cermep.fr)</p> <h2>COPYRIGHTS</h2>
<p>Copyrights 2005 by Anthonin Reilhac</p>
