---
title: "Build_path_prefix_map(3)"
name: "build_path_prefix_map"
section: "3"
letter: "b"
url: "/docs/linux/man/3-build_path_prefix_map/"
description: "Build_path_prefix_map – Rewrite paths for reproducible builds"
---

<p>Build_path_prefix_map – Rewrite paths for reproducible builds</p> <h2>Module</h2>
<p>Module Build_path_prefix_map</p> <h2>Documentation</h2>
<p>Module <b>Build_path_prefix_map</b> <br/> : <b>sig end</b></p>

<p>Rewrite paths for reproducible builds</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>
<p>See the BUILD_PATH_PREFIX_MAP spec</p>

<p><i>type path</i> = <b>string</b></p>

<p><i>type path_prefix</i> = <b>string</b></p>

<p><i>type error_message</i> = <b>string</b></p>

<p><i>val encode_prefix</i> : <b>path_prefix -&gt; string</b></p>

<p><i>val decode_prefix</i> : <b>string -&gt;</b> <b>(path_prefix, error_message)</b> <b>result</b></p>

<p><i>type pair</i> = { <br/> target : <b>path_prefix</b> ; <br/> source : <b>path_prefix</b> ; <br/> }</p>

<p><i>val encode_pair</i> : <b>pair -&gt; string</b></p>

<p><i>val decode_pair</i> : <b>string -&gt;</b> <b>(pair, error_message)</b> <b>result</b></p>

<p><i>type map</i> = <b>pair option list</b></p>

<p><i>val encode_map</i> : <b>map -&gt; string</b></p>

<p><i>val decode_map</i> : <b>string -&gt;</b> <b>(map, error_message)</b> <b>result</b></p>

<p><i>val rewrite_first</i> : <b>map -&gt;</b> <b>path -&gt; path option</b></p>

<p><b>rewrite_first map path</b> tries to find a source in <b>map</b> that is a prefix of the input <b>path</b> . If it succeeds, it replaces this prefix with the corresponding target. If it fails, it just returns <b>None</b> .</p>

<p><i>val rewrite_all</i> : <b>map -&gt;</b> <b>path -&gt; path list</b></p>

<p><b>rewrite_all map path</b> finds all sources in <b>map</b> that are a prefix of the input <b>path</b> . For each matching source, in priority order, it replaces this prefix with the corresponding target and adds the result to the returned list. If there are no matches, it just returns <b>[]</b> .</p>

<p><i>val rewrite</i> : <b>map -&gt;</b> <b>path -&gt; path</b></p>

<p><b>rewrite path</b> uses <b>rewrite_first</b> to try to find a mapping for path. If found, it returns that, otherwise it just returns <b>path</b> .</p>
