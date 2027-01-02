---
title: "weaver(1)"
name: "weaver"
section: "1"
letter: "w"
url: "/docs/linux/man/1-weaver/"
description: "weaver – workflow engine for executing distributed workflows"
---

<p><b>weaver</b> - workflow engine for executing distributed workflows</p>
 <h2>SYNOPSIS</h2>
<pre><code>weaver [options] &lt;weaverfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>Weaver</b> is a high level interface to <b>makeflow</b>. A <b>weaver</b> input file is written in <b>python</b>, with the definition of functions to be applied on sets of files. <b>weaver</b> interprets this input file and generates a workflow specification that can be executed by <b>makeflow</b>. This allows an straightforward implementation of different workflow execution patterns, such as MapReduce, and AllPairs.</p>

<dl> 
 
<dd> <pre>				      /--------				    +-+ Python |
				    | ---+----/
+---------------------------------+ |     | Generate DAG
|	      Weaver		  +-+     v
+---------------------------------+   /-------|	     Makeflow		  +---+  DAG  |
+--------+-----------+-----+------+   -------/
| Condor | WorkQueue | SGE | Unix +-+     | Dispatch Jobs
+--------+-----------+-----+------+ |     v
				    | /-------				    +-+ Jobs  |
				      -------/
    </pre> </dd>
</dl> <h2>OPTIONS</h2>
<p>By default, running weaver on a <i>&lt;weaverfile&gt;</i> generates an input file for makeflow, <i>&lt;Makeflow&gt;</i>, and a directory, <i>&lt;_Stash&gt;</i>, in which intermediate files are stored.</p>
<p>General options:</p>
<dl> 
<dt><b> -h</b></dt> 
<dd>Give help information.</dd> 
<dt><b> -W</b></dt> 
<dd>Stop on warnings.</dd> 
<dt><b> -g</b></dt> 
<dd>Include debugging symbols in DAG.</dd> 
<dt><b> -I</b></dt> 
<dd>Do not automatically import built-ins.</dd> 
<dt><b> -N</b></dt> 
<dd>Do not normalize paths.</dd> 
<dt><b> -b <i>&lt;options&gt;</i></b></dt> 
<dd>Set batch job options (cpu, memory, disk, batch, local, collect).</dd> 
<dt><b> -d <i>&lt;subsystem&gt;</i></b></dt> 
<dd>Enable debugging for subsystem.</dd> 
<dt><b> -o <i>&lt;log_path&gt;</i></b></dt> 
<dd>Set log path (default: stderr).</dd> 
<dt><b> -O <i>&lt;directory&gt;</i></b></dt> 
<dd>Set stash output directory (default <i>&lt;_Stash&gt;</i>).  <p>Optimization Options:</p> </dd> 
<dt><b> -a</b></dt> 
<dd>Automatically nest abstractions.</dd> 
<dt><b> -t <i>&lt;group_size&gt;</i></b></dt> 
<dd>Inline tasks based on group size. <p>Engine Options:</p>  </dd> 
<dt><b> -x</b></dt> 
<dd>Execute DAG using workflow engine after compiling.</dd> 
<dt><b> -e <i>&lt;arguments&gt;</i></b></dt> 
<dd>Set arguments to workflow engine when executing.</dd> 
<dt><b> -w <i>&lt;wrapper&gt;</i></b></dt> 
<dd>Set workflow engine wrapper.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p><b>Weaver</b> expresses common workflow patterns succinctly. For example, with only the following three lines of code we can express a <b>map</b> pattern, in which we convert some images to the jpeg format:</p>

<dl> 
 
<dd> <pre>convert = ParseFunction('convert {IN} {OUT}')
dataset = Glob('/usr/share/pixmaps/*.xpm')
jpgs    = Map(convert, dataset, '{basename_woext}.jpg')
    </pre> </dd>
</dl>
<p>Please refer to cctools/doc/weaver_examples for further information.</p>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
