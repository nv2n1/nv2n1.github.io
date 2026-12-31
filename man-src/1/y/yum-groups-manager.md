---

title: "yum-groups-manager(1)"
name: "yum-groups-manager"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yum-groups-manager/"
description: "yum-groups-manager – redirecting to DNF groups-manager Plugin"
---

<p>yum-groups-manager – redirecting to DNF groups-manager Plugin</p>
<p>Create and edit groups repository metadata files.</p> <h2>SYNOPSIS</h2>
<pre><code>dnf groups-manager [options] [package-name-spec [package-name-spec ...]]</code></pre><h2>DESCRIPTION</h2>
<p>groups-manager plugin is used to create or edit a group metadata file for a repository. This is often much easier than writing/editing the XML by hand. The groups-manager can load an entire file of groups metadata and either create a new group or edit an existing group and then write all of the groups metadata back out.</p> <h2>ARGUMENTS</h2> <dl> 
<dt><b><b>&lt;package-name-spec&gt;</b></b></dt> 
<dd>Package to add to a group or remove from a group.</dd>
</dl><h2>OPTIONS</h2>
<p>All general DNF options are accepted, see <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p> <dl> 
<dt><b><b>--load=&lt;path_to_comps.xml&gt;</b></b></dt> 
<dd>Load the groups metadata information from the specified file before performing any operations. Metadata from all files are merged together if the option is specified multiple times.</dd> 
<dt><b><b>--save=&lt;path_to_comps.xml&gt;</b></b></dt> 
<dd>Save the result to this file. You can specify the name of a file you are loading from as the data will only be saved when all the operations have been performed. This option can also be specified multiple times.</dd> 
<dt><b><b>--merge=&lt;path_to_comps.xml&gt;</b></b></dt> 
<dd>This is the same as loading and saving a file, however the “merge” file is loaded before any others and saved last.</dd> 
<dt><b><b>--print</b></b></dt> 
<dd>Also print the result to stdout.</dd> 
<dt><b><b>--id=&lt;id&gt;</b></b></dt> 
<dd>The id to lookup/use for the group. If you don’t specify an <b>&lt;id&gt;</b>, but do specify a name that doesn’t refer to an existing group, then an id for the group is generated based on the name.</dd> 
<dt><b><b>-n &lt;name&gt;, --name=&lt;name&gt;</b></b></dt> 
<dd>The name to lookup/use for the group. If you specify an existing group id, then the group with that id will have it’s name changed to this value.</dd> 
<dt><b><b>--description=&lt;description&gt;</b></b></dt> 
<dd>The description to use for the group.</dd> 
<dt><b><b>--display-order=&lt;display_order&gt;</b></b></dt> 
<dd>Change the integer which controls the order groups are presented in, for example in <b>dnf grouplist</b>.</dd> 
<dt><b><b>--translated-name=&lt;lang:text&gt;</b></b></dt> 
<dd>A translation of the group name in the given language. The syntax is <b>lang:text</b>. Eg. <b>en:my-group-name-in-english</b></dd> 
<dt><b><b>--translated-description=&lt;lang:text&gt;</b></b></dt> 
<dd>A translation of the group description in the given language. The syntax is <b>lang:text</b>. Eg. <b>en:my-group-description-in-english</b>.</dd> 
<dt><b><b>--user-visible</b></b></dt> 
<dd>Make the group visible in <b>dnf grouplist</b> (this is the default).</dd> 
<dt><b><b>--not-user-visible</b></b></dt> 
<dd>Make the group not visible in <b>dnf grouplist</b>.</dd> 
<dt><b><b>--mandatory</b></b></dt> 
<dd>Store the package names specified within the mandatory section of the specified group, the default is to use the default section.</dd> 
<dt><b><b>--optional</b></b></dt> 
<dd>Store the package names specified within the optional section of the specified group, the default is to use the default section.</dd> 
<dt><b><b>--remove</b></b></dt> 
<dd>Instead of adding packages remove them. Note that the packages are removed from all sections (default, mandatory and optional).</dd> 
<dt><b><b>--dependencies</b></b></dt> 
<dd>Also include the names of the direct dependencies for each package specified.</dd>
</dl><h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
