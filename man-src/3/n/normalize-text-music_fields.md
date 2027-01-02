---
title: "Normalize::Text::Music_Fields(3)"
name: "normalize-text-music_fields"
section: "3"
letter: "n"
url: "/docs/linux/man/3-normalize-text-music_fields/"
description: "Normalize::Text::Music_Fields – normalize names of people's and (musical) works."
---

<p>Normalize::Text::Music_Fields – normalize names of people's and (musical) works.</p> <h2>SYNOPSIS</h2>
<pre><code>   $name = $obj-&gt;Normalize::Text::Music_Fields::normalize_person($name);
   $work = $obj-&gt;Normalize::Text::Music_Fields::normalize_piece($work);
 # $obj should have methods `name_for_field_normalization', 'shorted_person'</code></pre><h2>DESCRIPTION</h2>
<p>Databases of names and of works-per-name are taken from plain-text files (optionally in mail-header format). Names are stored in <i>*.lst</i> files. Works are stored in <i>.comp</i> files named after the shortened name of the composer.</p>
<p>The directories of these files are looked in the environment variable &quot;MUSIC_FIELDS_PATH&quot; (if defined, split the same way as &quot;PATH&quot;), or in &quot;$ENV{HOME}/.music_fields&quot;, and &quot;-&quot; (and &quot;-&quot; is replaced by the directory named as the module file with <i>.pm</i> dropped). At runtime, one can replace the list by calling function <b>Normalize::Text::Music_Fields::set_path()</b> with the list of directories as the argument.</p>
<p>(Since parsed files are cached, replacing the directory list should be done as early as possible.)</p>
<p>Files may be managed with utility subroutines provided with the module:</p>

<pre> # Translate from one-per-line to mail-header format:
 perl -wple &quot;BEGIN {print q(# format = mail-header)} s/#\s*normalized\s*$//; $_ = qq(Title: $_) unless /^\s*(#|$)/; $_ = qq(\n$_) if $p and not /^##/; $_ .= qq(\n) unless $p = /^##/&quot; Normalize::Text::Music_Fields-G_Gershwin.comp &gt;Music_Fields-G_Gershwin.comp-mail
 # (inverse transformation:) Dump pieces listed in mail-header format
 perl -MNormalize::Text::Music_Fields -wle &quot;print for Normalize::Text::Music_Fields::read_composer_file(shift, shift)&quot; gershwin Music_Fields-G_Gershwin.comp-mail &gt; o
 # Normalize data in 1-line-per piece format
 perl -MNormalize::Text::Music_Fields -wle &quot;Normalize::Text::Music_Fields::prepare_tag_object_comp(shift)-&gt;Normalize::Text::Music_Fields::normalize_file_lines(shift)&quot;
 # Create a mail-header file from a semi-processed (with &quot;bold&quot; fields)
 # mail-header file (with xml escapes, preceded by opus number)
 perl -MNormalize::Text::Music_Fields -00wnle &quot;BEGIN {$tag = Normalize::Text::Music_Fields::prepare_tag_object_comp(shift @ARGV); print q(# format = mail-header)} print Normalize::Text::Music_Fields::emit_as_mail_header($tag,$_, q(bold,xml,opus),$pre)&quot; shostakovich  o-xslt-better &gt;Music_Fields-D_Shostakovich.comp-mail1
 # Likewise, from work-per-line with opus-numbers:
 perl -MNormalize::Text::Music_Fields -wnle &quot;BEGIN {$tag = Normalize::Text::Music_Fields::prepare_tag_object_comp(shift @ARGV); print qq(# format = mail-header\n)} print Normalize::Text::Music_Fields::emit_as_mail_header($tag,$_, q(opus), $pre)&quot; schnittke  o-schnittke-better  &gt;Music_Fields-A_Schnittke.comp-mail2
 # A primitive tool for merging additional info into the database:
 perl -MNormalize::Text::Music_Fields -wnle &quot;BEGIN {$tag = Normalize::Text::Music_Fields::prepare_tag_object_comp(shift @ARGV); print qq(# format = mail-header\n)} next unless s/^\s*\+\+\s*//; print Normalize::Text::Music_Fields::merge_info($tag,$_, q(opus,xml), qr(^(58|70|76|116|118|119)($|-)))&quot; brahms o-brahms-op-no1-xslt
 # Minimal consistency check of persons database.
 perl -MNormalize::Text::Music_Fields -wle &quot;BEGIN{binmode $_, ':encoding(cp866)' for \*STDIN, \*STDOUT, \*STDERR} print Normalize::Text::Music_Fields-&gt;check_persons&quot;
 # Minimal testing code:
 perl -MNormalize::Text::Music_Fields -e Normalize::Text::Music_Fields::test_normalize_piece
</pre>
<p>It may be easier to type these examples if one uses &quot;manage_M_N_F.pm&quot;, which exports the mentioned subroutines to the main namespace (available in <i>examples</i> directory of a distribution of &quot;MP3::Tag&quot;). E.g., the last example becomes:</p>

<pre> perl -Mmanage_M_N_F -e test_normalize_piece
</pre>
