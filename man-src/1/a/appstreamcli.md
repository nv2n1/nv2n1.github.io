---

title: "appstreamcli(1)"
name: "appstreamcli"
section: "1"
letter: "a"
url: "/docs/linux/man/1-appstreamcli/"
description: "appstreamcli – Handle AppStream metadata formats and query AppStream data"
---

<p>appstreamcli – Handle AppStream metadata formats and query AppStream data</p> <h2>SYNOPSIS</h2>
<pre><code>appstreamcli [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>appstreamcli</b> command.</p>
<p><b>appstreamcli</b> is a small helper tool to work with AppStream metadata and access the AppStream component index from the command-line. The AppStream component index contains a list of all available software components for your distribution, matched to their package names. It is generated using AppStream XML or Debian DEP-11 data, which is provided by your distributor.</p>
<p>For more information about the AppStream project and the other components which are part of it, take a look at the AppStream pages at <b>Freedesktop.org</b>[1].</p> <h2>OPTIONS</h2>
<p><b>get </b><b></b><i>ID</i></p>
<p>Get a component from the metadata pool by its identifier.</p>
<p><b>s</b>, <b>search </b><b></b><i>TERM</i></p>
<p>Search the AppStream component pool for a given search term.</p>
<p><b>what-provides </b><b></b><i>TYPE</i><b> </b><b></b><i>TERM</i></p>
<p>Return components which provide a given item. An item type can be specified using the <b></b><i>TYPE</i> parameter, a value to search for has to be supplied using the <b></b><i>TERM</i> parameter.</p><p>Examples:</p>
<p>Get components which handle the &quot;text/xml&quot; mediatype.</p>
<p><b>appstreamcli</b> what-provides mediatype &quot;text/xml&quot;</p>
<p>Get component which provides the &quot;libfoo.so.2&quot; library.</p>
<p><b>appstreamcli</b> what-provides lib libfoo.so.2</p> <p><b>list-reviews </b><b></b><i>ID</i></p>
<p>List user reviews for the software component with the given ID, fetched from an online service compatible with the Open Desktop Ratings Service (ODRS).</p><p>The reviews are sorted by how helpful other users found them, with the amount of reviews shown at once limited via the <b>--limit</b> flag. Subsequent result pages can be requested using the <b>--start</b> flag, which sets the index of the first review to fetch.</p>
<p>By default, reviews matching the current system locale are preferred, use the <b>--locale</b> flag to select a different locale instead. The <b>--server</b> flag can be used to fetch reviews from a different ODRS-compatible server instead of the default one.</p> <p><b>refresh</b>, <b>refresh-cache</b></p>
<p>Trigger a database refresh, if necessary. In case you want to force the database to be rebuilt, supply the <b>--force</b> flag.</p><p>This command must be executed with root permission.</p> <p><b>status</b></p>
<p>Display various information about the installed metadata and the metadata cache.</p>
<p><b>os-info</b></p>
<p>Show information about the current operating system from the metadata index. This requires the operating system to provide a operating-system component for itself.</p>
<p><b>dump </b><b></b><i>ID</i></p>
<p>Dump the complete XML descriptions of components with the given ID that were found in the metadata pool.</p>
<p><b>validate </b><b></b><i>FILES</i></p>
<p>Validate AppStream XML metadata for compliance with the specification.</p><p>Both XML metadata types, upstream and distro XML, are handled. The format type which should be validated is determined automatically.</p>
<p>The <b>--pedantic</b> flag triggers a more pedantic validation of the file, including minor and style issues in the report.</p> <p><b>validate-tree </b><b></b><i>DIRECTORY</i></p>
<p>Validate AppStream XML metadata found in a file-tree.</p><p>This performs a standard validation of all found metadata, but also checks for additional errors, like the presence of .desktop files and validity of other additional metadata.</p> <p><b>check-license </b><b></b><i>LICENSE</i></p>
<p>Test a license string or license expression for validity and display details about it.</p><p>This will check whether the license string is considered to be valid for AppStream, and return a non-zero exit code if it is not. The command will also display useful information like the canonical ID of a license, whether it is suitable as license for AppStream metadata, and whether the license is considered to be for Free and Open Source software or proprietary software.</p>
<p>AppStream will consider any license as Free and Open Source that is marked as suitable by either the Free Software Foundation (FSF), Open Source Initiative (OSI) or explicit license list of the Debian Free Software Guidelines (DFSG).</p> <p><b>install </b><b></b><i>ID</i></p>
<p>Install a software component by its ID using the package manager or Flatpak.</p><p>This resolves the AppStream component ID to an installation candidate and then calls either the native package manager or Flatpak (if available) to install the component.</p> <p><b>remove </b><b></b><i>ID</i></p>
<p>Uninstall a software component by its ID using the package manager or Flatpak.</p><p>This will uninstall software matching the selected ID using either the native package manager or Flatpak (if available).</p> <p><b>put </b><b></b><i>FILE</i></p>
<p>Install a metadata file into the right directory on the current machine.</p>
<p><b>compare-versions</b>, <b>vercmp </b><b></b><i>VER1</i><b> </b><b></b><i>[CMP]</i><b> </b><b></b><i>VER2</i></p>
<p>Compare two version numbers. If two version numbers are given as parameters, the versions will be compared and the comparison result will be printed to stdout.</p><p>If a version number, a comparison operator and another version number are passed in as parameter, the result of the comparison operation will be printed to stdout, and <b>appstreamcli</b> will exit with a non-zero exit status in case the comparison failed. The comparison operator can be one of the following:</p>

<p>•eq - Equal to</p>

<p>•ne - Not equal to</p>

<p>•lt - Less than</p>

<p>•gt - Greater than</p>

<p>•le - Less than or equal to</p>

<p>•ge - Greater than or equal to</p> <p><b>new-template </b><b></b><i>TYPE</i><b> </b><b></b><i>FILE</i></p>
<p>Create a metainfo file template to be used by software projects. The <b>--from-desktop</b> option can be used to use a .desktop file as template for generating the example file.</p><p>The generated files contain example entries which need to be filed in with the actual desired values by the project author.</p>
<p>The first <i>TYPE</i> parameter is the name of an AppStream component type. For a complete list check out <b>the documentation</b>[2] or the help output of <b>appstreamcli</b> for this subcommand.</p> <p><b>make-desktop-file </b><b></b><i>MI_FILE</i><b> </b><b></b><i>DESKTOP_FILE</i></p>
<p>Create a XDG desktop-entry file from a metainfo file. If the desktop-entry file specified in <i>DESKTOP_FILE</i> already exists, it will get extended with the new information extracted from the metainfo file. Otherwise a new file will be created.</p><p>This command will use the first binary mentioned in a provides tag of the component for the Exec= field of the new desktop-entry file. If this is not the desired behavior, the <b>--exec</b> flag can be used to explicitly define a binary to launch. Other methods of launching the application are currently not supported.</p>
<p>In order to generate a proper desktop-entry, this command assumes that not only the minimally required tags for an AppStream component are set, but also that it has an &lt;icon/&gt; tag of type &quot;stock&quot; to describe the stock icon that should be used as well as a &lt;categories/&gt; tag containing the categories the application should be placed in.</p> <p><b>news-to-metainfo </b><b></b><i>NEWS_FILE</i><b> </b><b></b><i>MI_FILE</i><b> </b><b></b><i>[OUT_FILE]</i></p>
<p>This command converts a NEWS file as used by many open source projects into the XML used by AppStream. Since NEWS files are free text, a lot of heuristics will be applied to get reasonable results. The converter can also read a YAML version of the AppStream release description and convert it to XML as well. The metainfo file <i>MI_FILE</i> must exist, and any release entries it already contains will be replaced with the ones generated from <i>NEWS_FILE</i>. If <i>MI_FILE</i> is set to &quot;-&quot;, no metainfo file is read and only the generated release entries are written to stdout, without any wrapping component. If <i>[OUT_FILE]</i> is specified, instead of acting on <i>MI_FILE</i> the changed data will be written to the particular file. If it is set to &quot;-&quot;, the output will instead be written to stdout.</p><p>Instead of a metainfo file, <i>MI_FILE</i> may also be a release metadata file, that is an XML file with releases as its root element as used for external release information. An existing file is recognized by its root element, so the name it carries does not matter. Since such a file contains nothing but the release entries that are about to be written, it is also created if it does not exist yet. This only applies to files named *.releases.xml, the names mandated by the specification; any other nonexistent file is an error.</p>
<p>The <b>--format</b> option can be used to enforce reading the input file in a specific format (&quot;text&quot;, &quot;markdown&quot; or &quot;yaml&quot;) in case the format autodetection fails. The <b>--limit</b> option is used to limit the amount of release entries written (the newest entries will always be first). The <b>--translatable-count</b> option limits the number of release descriptions that are marked as translatable, again counted from the newest entry. Descriptions of any older release will be marked with translate=&quot;no&quot;, so they do not end up in the translation template.</p> <p><b>metainfo-to-news </b><b></b><i>MI_FILE</i><b> </b><b></b><i>NEWS_FILE</i></p>
<p>This command reverses the <b>news-to-metainfo</b> command and writes a NEWS file as text or YAML using the XML contained in a metainfo file or in a release metadata file. If <i>NEWS_FILE</i> is set to &quot;-&quot;, the resulting data will be written to stdout instead of to a file.</p><p>If <i>MI_FILE</i> is a metainfo file that keeps its release information in an external file (&lt;releases type=&quot;external&quot;/&gt;), this command will fail and ask for the release metadata file to be passed instead, as the referenced data is not part of the metainfo file itself.</p>
<p>The <b>--format</b> option can be used to explicitly specify the output format (&quot;yaml&quot;, &quot;text&quot; or &quot;markdown&quot;). If it is not set, <b>appstreamcli</b> will guess which format is most suitable based on the name of <i>NEWS_FILE</i>; it is therefore required when writing to stdout.</p> <p><b>convert </b><b></b><i>FILE1</i><b> </b><b></b><i>FILE1</i></p>
<p>Converts AppStream XML metadata into its YAML representation and vice versa.</p>
<p><b>compose</b></p>
<p>Composes an AppStream metadata catalog from a directory tree with metainfo files. This command is only available if the org.freedesktop.appstream.compose component is installed. See <b>appstreamcli-compose</b>(1) for more information.</p>
<p><b>--details</b></p>
<p>Print out more information about a found component.</p>
<p><b>--no-color</b></p>
<p>Don't print colored output.</p>
<p><b>--no-net</b></p>
<p>Do not access the network when validating metadata.</p><p>The same effect can be achieved by setting the <b>AS_VALIDATE_NONET</b> environment variable before running <b>appstreamcli</b>.</p> <p><b>--version</b></p>
<p>Display the version number of <b>appstreamcli</b></p> <h2>SEE ALSO</h2>
<p><b>pkgcli</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Matthias Klumpp &lt;matthias@tenstral.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2012-2026 Matthias Klumpp</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Freedesktop.org</dd>
</dl>
<p>https://www.freedesktop.org/wiki/Distributions/AppStream/</p>
<dl> 
<dt> 2.</dt> 
<dd>the documentation</dd>
</dl>
<p>https://www.freedesktop.org/software/appstream/docs/chap-Metadata.html</p>
