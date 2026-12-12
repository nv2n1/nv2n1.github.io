---
title: "stdfilesystempathhas_root_pathstdfilesystempathhas_root_name(3)"
name: "stdfilesystempathhas_root_pathstdfilesystempathhas_root_name"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdfilesystempathhas_root_pathstdfilesystempathhas_root_name/"
description: "std::filesystem::path::has_root_path,std::filesystem::path::has_root_name, – std::filesystem::path::has_root_path,std::filesystem::path::has_root_name,"
---

<p>std::filesystem::path::has_root_path,std::filesystem::path::has_root_name, &#8211; std::filesystem::path::has_root_path,std::filesystem::path::has_root_name,</p>
<h2>Synopsis</h2>
<p>&nbsp;std::filesystem::path::has_parent_path, std::filesystem::path::has_filename,<br/>
&nbsp;std::filesystem::path::has_stem, std::filesystem::path::has_extension<br/>
bool has_root_path()&nbsp;const;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(1)</code>&nbsp;<i>(since C++17)</i><br/>
bool has_root_name()&nbsp;const;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(2)</code>&nbsp;<i>(since C++17)</i><br/>
bool has_root_directory()&nbsp;const;&nbsp;<code>(3)</code>&nbsp;<i>(since C++17)</i><br/>
bool has_relative_path()&nbsp;const;&nbsp;&nbsp;<code>(4)</code>&nbsp;<i>(since C++17)</i><br/>
bool has_parent_path()&nbsp;const;&nbsp;&nbsp;&nbsp;&nbsp;<code>(5)</code>&nbsp;<i>(since C++17)</i><br/>
bool has_filename()&nbsp;const;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(6)</code>&nbsp;<i>(since C++17)</i><br/>
bool has_stem()&nbsp;const;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(7)</code>&nbsp;<i>(since C++17)</i><br/>
bool has_extension()&nbsp;const;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(8)</code>&nbsp;<i>(since C++17)</i><br/>
Checks whether the path contains the corresponding path element.<br/>
1)&nbsp;Checks whether root_path()&nbsp;is empty.<br/>
2)&nbsp;Checks whether root_name()&nbsp;is empty.<br/>
3)&nbsp;Checks whether root_directory()&nbsp;is empty.<br/>
4)&nbsp;Checks whether relative_path()&nbsp;is empty.<br/>
5)&nbsp;Checks whether parent_path()&nbsp;is empty.<br/>
6)&nbsp;Checks whether filename()&nbsp;is empty.<br/>
7)&nbsp;Checks whether stem()&nbsp;is empty.<br/>
8)&nbsp;Checks whether extension()&nbsp;is empty. </p>
<h2>Parameters</h2>
<p><i>(none)</i></p>
<h2>Return value</h2>
<p>true if the corresponding path component is not empty, false otherwise. </p>
<h2>Exceptions</h2>
<p><i>(none)</i></p>
<h2>See also</h2>
<p>empty checks if the path is empty<br/>
<i>(public member function)</i> </p>
