---
title: "stdexperimentalfilesystemfile_type(3)"
name: "stdexperimentalfilesystemfile_type"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdexperimentalfilesystemfile_type/"
description: "std::experimental::filesystem::file_type - std::experimental::filesystem::file_type"
---

std::experimental::filesystem::file_type - std::experimental::filesystem::file_type

<h2>Synopsis</h2>

<pre><code>Defined in header &lt;experimental/filesystem&gt;
enum class file_type {
    none = 0,
    not_found = -1,
    regular = 1,
    directory = 2,
    symlink = 3,                                 (filesystem TS)
    block = 4,
    character = 5,
    fifo = 6,
    socket = 7,
    unknown = 8
};</code></pre> 
Indicates a type of a file or directory a path refers to. 
&nbsp;This section is incomplete 

<h2>Constants</h2>

Constant Meaning 
none indicates that the file status has not been evaluated yet, or an error occurred when evaluating it 
not_found indicates that the file was not found (this is not considered an error) 
regular a regular file 
directory a directory 
symlink a symbolic link 
block a block special file 
character a character special file 
fifo a FIFO (also known as pipe) file 
socket a socket file 
unknown an unknown file

<h2>See also</h2>

&nbsp;This section is incomplete 
