---
title: "git-repo(1)"
name: "git-repo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-repo/"
description: "git-repo – Retrieve information about the repository"
---

<p>git-repo – Retrieve information about the repository</p> <h2>SYNOPSIS</h2>
<pre><code>git repo info [--format=(lines|nul) | -z] [--all | &lt;key&gt;...]
git repo info --keys [--format=(lines|nul) | -z]
git repo structure [--format=(table|lines|nul) | -z]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve information about the repository.</p>
<p>THIS COMMAND IS EXPERIMENTAL. THE BEHAVIOR MAY CHANGE.</p> <h2>COMMANDS</h2>
<p><b>info</b> [<b>--format=</b>(<b>lines</b>|<b>nul</b>) | <b>-z</b>] [<b>--all</b> | <i>&lt;key&gt;</i>...]</p>
<p>Retrieve metadata-related information about the current repository. Only the requested data will be returned based on their keys (see &quot;INFO KEYS&quot; section below).</p><p>The values are returned in the same order in which their respective keys were requested. The <b>--all</b> flag requests the values for all the available keys.</p>
<p>The output format can be chosen through the flag <b>--format</b>. Two formats are supported:</p>
<p><b>lines</b></p>
<p>Output key-value pairs one per line using the <b>=</b> character as the delimiter between the key and the value. Values containing &quot;unusual&quot; characters are quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). This is the default.</p>
<p><b>nul</b></p>
<p>Similar to <b>lines</b>, but using a newline character as the delimiter between the key and the value and using a <i>NUL</i> character after each value. This format is better suited for being parsed by another applications than <b>lines</b>. Unlike in the <b>lines</b> format, the values are never quoted.</p><p><b>-z</b> is an alias for <b>--format=nul</b>.</p> <p><b>info</b> <b>--keys</b> [<b>--format=</b>(<b>lines</b>|<b>nul</b>) | <b>-z</b>]</p>
<p>List all the available keys, one per line. The output format can be chosen through the flag <b>--format</b>. The following formats are supported:</p><p><b>lines</b></p>
<p>Output the keys one per line. This is the default.</p>
<p><b>nul</b></p>
<p>Similar to <b>lines</b>, but using a <i>NUL</i> character after each value.</p> <p><b>structure</b> [<b>--format=</b>(<b>table</b>|<b>lines</b>|<b>nul</b>) | <b>-z</b>]</p>
<p>Retrieve statistics about the current repository structure. The following kinds of information are reported:</p>
<p>•Reference counts categorized by type</p>

<p>•Reachable object counts categorized by type</p>

<p>•Total inflated size of reachable objects by type</p>

<p>•Total disk size of reachable objects by type</p>

<p>•Largest reachable objects in the repository by type</p><p>The output format can be chosen through the flag <b>--format</b>. Three formats are supported:</p>
<p><b>table</b></p>
<p>Outputs repository stats in a human-friendly table. This format may change and is not intended for machine parsing. This is the default format.</p>
<p><b>lines</b></p>
<p>Each line of output contains a key-value pair for a repository stat. The <i>=</i> character is used to delimit between the key and the value. Values containing &quot;unusual&quot; characters are quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p>
<p><b>nul</b></p>
<p>Similar to <b>lines</b>, but uses a <i>NUL</i> character to delimit between key-value pairs instead of a newline. Also uses a newline character as the delimiter between the key and value instead of <i>=</i>. Unlike the <b>lines</b> format, values containing &quot;unusual&quot; characters are never quoted.</p><p><b>-z</b> is an alias for <b>--format=nul</b>.</p> <h2>INFO KEYS</h2>
<p>In order to obtain a set of values from <b>git</b> <b>repo</b> <b>info</b>, you should provide the keys that identify them. Here’s a list of the available keys and the values that they return:</p>
<p><b>layout.bare</b></p>
<p><b>true</b> if this is a bare repository, otherwise <b>false</b>.</p>
<p><b>layout.shallow</b></p>
<p><b>true</b> if this is a shallow repository, otherwise <b>false</b>.</p>
<p><b>object.format</b></p>
<p>The object format (hash algorithm) used in the repository.</p>
<p><b>references.format</b></p>
<p>The reference storage format. The valid values are:</p><p><b>files</b></p>
<p>for loose files with packed-refs. This is the default.</p>
<p><b>reftable</b></p>
<p>for the reftable format.</p> <h2>EXAMPLES</h2>
<p>•Retrieves the reference format of the current repository:</p> <pre>git repo info references.format</pre>  
<p>•Retrieves whether the current repository is bare and whether it is shallow using the <b>nul</b> format:</p> <pre>git repo info --format=nul layout.bare layout.shallow</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-rev-parse/">git-rev-parse</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
