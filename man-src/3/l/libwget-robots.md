---
title: "libwget-robots(3)"
name: "libwget-robots"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-robots/"
description: "libwget-robots – Robots Exclusion file parser"
---

<p>libwget-robots – Robots Exclusion file parser</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct wget_robots_st</p><h3>Macros</h3><pre><code>#define parse_record_field(d, f)</code></pre><h3>Functions</h3><pre><code>int wget_robots_parse (wget_robots **_robots, const char *data, const char *client)
void wget_robots_free (wget_robots **robots)
int wget_robots_get_path_count (wget_robots *robots)
wget_string * wget_robots_get_path (wget_robots *robots, int index)
int wget_robots_get_sitemap_count (wget_robots *robots)
const char * wget_robots_get_sitemap (wget_robots *robots, int index)</code></pre><h2>Detailed Description</h2>
<p>The purpose of this set of functions is to parse a Robots Exclusion Standard file into a data structure for easy access.</p> <h2>Macro Definition Documentation</h2> <h3>#define parse_record_field( d, f)</h3>
<p><b>Value:</b></p>
<pre>parse_record_field(d, f, sizeof(f) - 1)</pre>

 <h2>Function Documentation</h2> <h3>int wget_robots_parse (wget_robots ** _robots, const char * data, const char * client)</h3>
<p><b>Parameters</b></p>
<p><i>data</i> Memory with robots.txt content (with trailing 0-byte)
<br/>
<i>client</i> Name of the client / user-agent</p>
<p><b>Returns</b></p>
<p>Return an allocated wget_robots structure or NULL on error</p>
<p>The function parses the robots.txt data in accordance to https://www.robotstxt.org/orig.html#format and returns a ROBOTS structure including a list of the disallowed paths and including a list of the sitemap files.</p>

<p>The ROBOTS structure has to be freed by calling <b>wget_robots_free()</b>.</p> <h3>void wget_robots_free (wget_robots ** robots)</h3>
<p><b>Parameters</b></p>
<p><i>robots</i> Pointer to Pointer to wget_robots structure</p>
<p><b>wget_robots_free()</b> free's the formerly allocated wget_robots structure.</p> <h3>int wget_robots_get_path_count (wget_robots * robots)</h3>
<p><b>Parameters</b></p>
<p><i>robots</i> Pointer to instance of wget_robots</p>
<p><b>Returns</b></p>
<p>Returns the number of paths listed in robots</p> <h3><b>wget_string</b> * wget_robots_get_path (wget_robots * robots, int index)</h3>
<p><b>Parameters</b></p>
<p><i>robots</i> Pointer to instance of wget_robots
<br/>
<i>index</i> Index of the wanted path</p>
<p><b>Returns</b></p>
<p>Returns the path at index or NULL</p> <h3>int wget_robots_get_sitemap_count (wget_robots * robots)</h3>
<p><b>Parameters</b></p>
<p><i>robots</i> Pointer to instance of wget_robots</p>
<p><b>Returns</b></p>
<p>Returns the number of sitemaps listed in robots</p> <h3>const char * wget_robots_get_sitemap (wget_robots * robots, int index)</h3>
<p><b>Parameters</b></p>
<p><i>robots</i> Pointer to instance of wget_robots
<br/>
<i>index</i> Index of the wanted sitemap URL</p>
<p><b>Returns</b></p>
<p>Returns the sitemap URL at index or NULL</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
