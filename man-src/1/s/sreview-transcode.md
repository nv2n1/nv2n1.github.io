---
title: "sreview-transcode(1)"
name: "sreview-transcode"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sreview-transcode/"
description: "sreview-transcode – transcode the output of sreview-cut into production-quality media files"
---

<p>sreview-transcode – transcode the output of sreview-cut into production-quality media files</p> <h2>SYNOPSIS</h2>
<pre><code>sreview-transcode TALKID</code></pre><h2>DESCRIPTION</h2>
<p>&quot;sreview-transcode&quot; performs the following actions:</p>
<ul> <li>Look up the talk with id TALKID in the database.</li> <li>Create the preroll slide from the preroll template, after applying template changes to it</li> <li>If a postroll template is defined, create the postroll slide using the same process as for the preroll slide. If no postroll template is defined, use the statically configured preroll</li> <li>If an apology template is defined and the current talk has an apology note that is not zero length and not NULL, create the apology slide for this talk</li> <li>Convert the preroll slide, postroll slide, and (if any) apology slide to a 5-second video with the same properties as the main raw video</li> <li>For each of the configured profiles, do a two-pass transcode of the concatenated version of preroll, apology (if available), main, and postroll videos to a production video</li>
</ul> <h2>CONFIGURATION</h2>
<p>&quot;sreview-transcode&quot; considers the following configuration values:</p>
<dl> 
<dt>dbistring</dt> 
<dd>The DBI string used to connect to the database</dd> 
<dt>pubdir</dt> 
<dd>The directory in which to find the output of &quot;sreview-cut&quot;</dd> 
<dt>outputdir</dt> 
<dd>The top-level directory in which to store production output data</dd> 
<dt>output_subdirs</dt> 
<dd>Array of fields on which to base subdirectories to be created under &quot;outputdir&quot;. The fields can be one or more of:</dd>
</dl> <dl> 
<dt>eventid</dt> 
<dd>The ID number of the event that this talk was recorded at</dd> 
<dt>event</dt> 
<dd>The name of the event that this talk was recorded at</dd> 
<dt>event_output</dt> 
<dd>The &quot;outputdir&quot; value in row of the events field of the event that this talk was recorded at.</dd> 
<dt>room</dt> 
<dd>The name of the room in which this talk was recorded</dd> 
<dt>date</dt> 
<dd>The date on which this talk occurred</dd> 
<dt>year</dt> 
<dd>The year in which this talk occurred</dd>
</dl> 
<dl> 
<dt>workdir</dt> 
<dd>The location where any temporary files are stored. Defaults to &quot;/tmp&quot;, but can be overridden if necessary. These temporary files are removed when &quot;sreview-transcode&quot; finishes.</dd> 
<dt>preroll_template</dt> 
<dd>The name of an SVG or Synfig template to be used for the preroll (i.e., opening credits). Required.</dd> 
<dt>postroll_template</dt> 
<dd>The name of an SVG or Synfig template to be used for the postroll (i.e., closing credits). Either this option or &quot;postroll&quot; is required.</dd> 
<dt>postroll</dt> 
<dd>The name of a PNG file to be used for the postroll (i.e., closing credits). Either this option or &quot;postroll_template&quot; is required.</dd> 
<dt>template_format</dt> 
<dd>Whether the preroll, postroll, and apology templates are in SVG or Synfig format. Currently, either all templates are SVG, or all templates are synfig; the two cannot be combined. <p>Valid values are &quot;svg&quot; (for SVG) or &quot;synfig&quot; (for synfig). Defaults to &quot;svg&quot;.</p> </dd> 
<dt>apology_template</dt> 
<dd>The name of an SVG template to be used for the apology slide (shown right after the opening credits if an apology was entered). Only required if at least one talk has an apology entered.</dd> 
<dt>input_profile</dt> 
<dd>A profile that generates videos which can be concatenated with input videos without re-transcoding anything. If not specified, uses the input video as a &quot;profile&quot;.</dd> 
<dt>output_profiles</dt> 
<dd>An array of profile names to be produced (see above for the details). Defaults to &quot;webm&quot;.</dd> 
<dt>embedded metadata</dt> 
<dd>The video files get metadata set based on the track data in the database. A useful set of metadata tags can be found in http://wiki.webmproject.org/webm-metadata/global-metadata, https://www.matroska.org/technical/tagging.html and /usr/share/doc/libimage-exiftool-perl/html/TagNames/Matroska.html. <p>The exact metadata is set using the &quot;metadata_templates&quot; configuration value. See SReview::Config::Common for details.</p> </dd>
</dl> <h2>SVG TRANSFORMATIONS</h2>
<p>The transformation performed over the SVG files is a simple &quot;sed&quot;-like replacement of input tags in the template file. All data is XML-escaped first, however.</p>
<p>The following tags can be set inside the SVG file:</p>
<dl> 
<dt>@SPEAKERS@</dt> 
<dd>The names of the speakers, in this format:</dd>
</dl> 
<p>Firstname Lastname, Firstname Lastname and Firstname Lastname</p> 
<dl> 
<dt>@ROOM@</dt> 
<dd>The name of the room where the talk was held.</dd> 
<dt>@TITLE@</dt> 
<dd>The title of the talk.</dd> 
<dt>@SUBTITLE@</dt> 
<dd>The subtitle of the talk.</dd> 
<dt>@DATE@</dt> 
<dd>The date on which the talk was held.</dd> 
<dt>@APOLOGY@</dt> 
<dd>The apology note defined for this talk.</dd>
</dl>
<p>If one of these fields has no data for the given talk, then the tag will be replaced by the empty string instead.</p>
<p>In addition, as of version 0.7, the template is processed by Mojo::Template with the SReview::Talk object for the current talk assigned to the $talk variable, which allows for far more flexibility. See the documentation of Mojo::Template for more details on that templating engine, and the documentation of SReview::Talk for the available values from that object.</p>
<p>(As an aside, the SVG transformations are actually implemented through SReview::Template::SVG. See the documentation for that module for details)</p> <h2>SEE ALSO</h2>
<p>sreview-cut, sreview-previews, sreview-skip, sreview-config, Media::Convert::Asset::ProfileFactory, SReview::Talk, Mojo::Template.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 311:</dt> 
<dd>'=item' outside of any '=over'</dd>
</dl>
