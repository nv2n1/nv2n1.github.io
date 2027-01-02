---
title: "edfhed(1)"
name: "edfhed"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edfhed/"
description: "edfhed – EDF header dumper/editor."
---

<p>	edfhed -- EDF header dumper/editor.</p> <h2>SYNOPSIS</h2>
<pre><code>edfhed [OPTIONS] FILE.edf ...</code></pre><h2>DESCRIPTION</h2>
<p><b>edfhed</b> is a terminal program to view the header of EDF files (with option <b>-b</b>, or without any options), or modify fields in the header (see options <b>-s</b>, <b>-T</b> and <b>-R</b>).</p>
<dl> 
<dt><b>-b</b>, <b>--no-channels</b></dt> 
<dd>Only dump general header fields (no channel details).</dd> 
<dt><b>-a</b>, <b>--with-annotations</b></dt> 
<dd>List embedded annotations if any.</dd> 
<dt><b>-R</b>, <b>--from-tree</b></dt> 
<dd>Given file location ‘Subject/Session/Episode.edf’, set <b>recording_id</b> to ‘Session/Episode’ and <b>patient_id</b> to ‘Subject’.</dd> 
<dt><b>-T</b>, <b>--from-mtime</b></dt> 
<dd>Set <b>recording_date</b> and <b>recording_time</b> fields to file modification date/time.</dd> 
<dt><b>-t</b>, <b>--touch-mtime</b></dt> 
<dd>Set file mtime to timestamp assembled from <b>recording_date</b> and <b>recording_time</b> fields (assuming local timezone).</dd> 
<dt><b>-s</b>, <b>--set</b>=[CH:]FIELD:VALUE</dt> 
<dd>Set FIELD to VALUE (in channel CH if specified, as a 1-based integer index). <p>Possible general fields are: <b>version_number</b>, <b>patient_id</b>, <b>recording_id</b>, <b>recording_date</b>, <b>recording_time</b>, <b>reserved</b> (remember that the contents of this field is significant wrt EDF/EDF+ distinction).</p> <p>The <b>version_number</b> field must match the string &quot;0      &quot; for the file to be recognised as a valid EDF by edfhed.</p> <p>Channel fields: <b>label</b>, <b>transducer_type</b>, <b>physical_dim</b>, <b>physical_min</b>, <b>physical_max</b>, <b>digital_min</b>, <b>digital_max</b>, <b>filtering_info</b>, <b>reserved</b>.</p> <p>Direct field assignment done via <b>--set</b> option(s) will override any assignments effected by options <b>-T</b> or <b>-R</b>.</p> </dd> 
<dt><b>-?, --help</b></dt> 
<dd>Give a brief options summary.</dd> 
<dt><b>--usage</b></dt> 
<dd>Display usage information.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display version.</dd>
</dl> <h2>USE WITH AGHERMANN</h2>
<p>For Aghermann to be able to manage an EDF file, all relevant fields in its header must be filled out correctly, as follows:</p>
<ul> <li><b>patient_id</b> uniquely identifies the subject;</li> <li><b>recording_id</b> identifies the recording session (out of several other such sessions, each containing the same series of episodes) and the individual episode. These two items must appear in one of the following combinations:</li>
</ul> <ul> <li>&quot;Session/Episode&quot;</li> <li>&quot;Session : Episode&quot;</li> <li>&quot;Episode (Session)&quot;</li>
</ul> <ul> <li><b>recording_date</b> and <b>recording_time</b> must (obviously) be both correct.</li> <li>Channel <i>label</i>s must be a valid System 10-20 channel designation, i.e., &quot;Nz&quot;, &quot;Fp1&quot;, &quot;Fpz&quot;, &quot;Fp2&quot;, &quot;AF7&quot;, &quot;AF3&quot;, &quot;AFz&quot;, &quot;AF4&quot;, &quot;AF8&quot;, &quot;F9&quot;, &quot;F7&quot;, &quot;F5&quot;, &quot;F3&quot;, &quot;F1&quot;, &quot;Fz&quot;, &quot;F2&quot;, &quot;F4&quot;, &quot;F6&quot;, &quot;F8&quot;, &quot;F10&quot;, &quot;FT9&quot;, &quot;FT7&quot;, &quot;FC5&quot;, &quot;FC3&quot;, &quot;FC1&quot;, &quot;FCz&quot;, &quot;FC2&quot;, &quot;FC4&quot;, &quot;FC6&quot;, &quot;FCT8&quot;, &quot;FT10&quot;, &quot;A1&quot;, &quot;T9&quot;, &quot;T7&quot;, &quot;C5&quot;, &quot;C3&quot;, &quot;C1&quot;, &quot;Cz&quot;, &quot;C2&quot;, &quot;C4&quot;, &quot;C6&quot;, &quot;T8&quot;, &quot;T10&quot;, &quot;A2&quot;, &quot;TP9&quot;, &quot;TP7&quot;, &quot;CP5&quot;, &quot;CP3&quot;, &quot;CP1&quot;, &quot;CPz&quot;, &quot;CP2&quot;, &quot;CP4&quot;, &quot;CP6&quot;, &quot;TP8&quot;, &quot;TP10&quot;, &quot;P9&quot;, &quot;P7&quot;, &quot;P5&quot;, &quot;P3&quot;, &quot;P1&quot;, &quot;Pz&quot;, &quot;P2&quot;, &quot;P4&quot;, &quot;P6&quot;, &quot;P8&quot;, &quot;P10&quot;, &quot;PO7&quot;, &quot;PO3&quot;, &quot;POz&quot;, &quot;PO4&quot;, &quot;PO8&quot;, &quot;O1&quot;, &quot;Oz&quot;, &quot;O2&quot;, &quot;Iz&quot;, plus a few channels of other signal types: &quot;Left&quot;, &quot;Right&quot;, &quot;Chin&quot;, <p>optionally prepended by signal type (&quot;EEG&quot;, &quot;EOG&quot;, &quot;EMG&quot;, &quot;ECG&quot;, &quot;ERG&quot;, &quot;NC&quot;, &quot;MEG&quot;, &quot;MCG&quot;, &quot;EP&quot;, &quot;Temp&quot;, &quot;Resp&quot;, &quot;SaO2&quot;, &quot;Light&quot;, &quot;Sound&quot;, &quot;Event&quot;, &quot;Freq&quot;) and a space.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>aghermann(1), edfhed-gtk(1), edfcat(1).</p> <h2>AUTHOR</h2>
<p>edfhed is written by Andrei Zavada &lt;johnhommer@gmail.com&gt; as part of the Aghermann project.</p>
