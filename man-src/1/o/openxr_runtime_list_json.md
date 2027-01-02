---
title: "openxr_runtime_list_json(1)"
name: "openxr_runtime_list_json"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openxr_runtime_list_json/"
description: "openxr_runtime_list_json – A small OpenXR application that reports information about your OpenXR runtime in a JSON format"
---

<p><code>openxr_runtime_list_json</code> – A small OpenXR application that reports information about your OpenXR runtime in a JSON format</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>openxr_runtime_list_json</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>openxr_runtime_list_json</code> is a small non-interactive application written using the OpenXR API, that outputs data about your runtime to standard output in a JSON format.</p>
<p>It accepts no arguments. The data reported is intended to resemble the file format used by OpenXR-Inventory, so that the output may redirected to a file and then edited to perform updates to that database.</p> <h2>EXIT STATUS</h2>
<p>The <code>openxr_runtime_list_json</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>openxr_runtime_list(1), https://github.com/KhronosGroup/OpenXR-Inventory , https://registry.khronos.org/OpenXR/ , https://github.com/KhronosGroup/OpenXR-SDK-Source/tree/main/src/tests/list_json</p>
