---
title: "Rex::Group::Lookup::XML(3)"
name: "rex-group-lookup-xml"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-group-lookup-xml/"
description: "Rex::Group::Lookup::XML – read hostnames and groups from a XML file"
---

<p>Rex::Group::Lookup::XML – read hostnames and groups from a XML file</p> <h2>DESCRIPTION</h2>
<p>With this module you can define hostgroups out of an xml file.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Group::Lookup::XML;
 groups_xml "file.xml";</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>groups_xml($file)</h3>
<p>With this function you can read groups from xml files.</p>
<p>File example:</p>

<pre> &lt;configuration&gt;
   &lt;group name=&quot;database&quot;&gt;
       &lt;server name=&quot;machine01&quot; user=&quot;root&quot; password=&quot;foob4r&quot; sudo=&quot;true&quot; hdd=&quot;300&quot; loc=&quot;/opt&quot; /&gt;
   &lt;/group&gt;
   &lt;group name=&quot;application&quot;&gt;
       &lt;server name=&quot;machine01&quot; user=&quot;root&quot; password=&quot;foob4r&quot; sudo=&quot;true&quot; hdd=&quot;50&quot; loc=&quot;/export&quot; /&gt;
       &lt;server name=&quot;machine02&quot; user=&quot;root&quot; password=&quot;foob5r&quot; sudo=&quot;true&quot;/&gt;
   &lt;/group&gt;
   &lt;group name=&quot;profiler&quot;&gt;
       &lt;server name=&quot;machine03&quot; user=&quot;root&quot; password=&quot;blue123&quot;/&gt;
   &lt;/group&gt;
 &lt;/configuration&gt;
</pre>
<p>The XML file is validated against the DTD schema stored in &quot;Rex::Group::Lookup::XML::$schema_file&quot; as string.</p> <h3>$schema_file</h3>
<p>A variable that contains the XSD schema for which the XML is validated against.</p>
