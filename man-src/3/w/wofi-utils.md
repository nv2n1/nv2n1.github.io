---
title: "wofi-utils(3)"
name: "wofi-utils"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wofi-utils/"
description: "wofi – Utility functions and documentation"
---

<p>wofi – Utility functions and documentation</p>
 <h2>DESCRIPTION</h2>
<p>The functions documented here are general utility functions. They are defined in utils.h.</p>
 <h2>UTILITY FUNCTIONS</h2>
<p>The following functions are general convenience functions.</p>

<dl> 
<dt><b>time_t utils_get_time_millis(void)</b></dt> 
<dd>Returns the current unix time in milliseconds.  </dd> 
<dt><b>void utils_sleep_millis(time_t millis)</b></dt> 
<dd>Sleeps for the specified amount of time. <p><b>time_t millis</b> - The time to sleep for in milliseconds.</p>  </dd> 
<dt><b>char* utils_concat(size_t arg_count, ...)</b></dt> 
<dd>Concatenates strings together. The returned result is newly allocated and must be freed by the caller when finished using it. <p><b>size_t arg_count</b> - The number of arguments provided</p> <p><b>varargs</b> - The list of strings to be concatenated.</p>  </dd> 
<dt><b>size_t utils_min(size_t n1, size_t n2)</b></dt> 
<dd>Returns the smaller of the two inputs. <p><b>size_t n1</b> - The first number.</p> <p><b>size_t n2</b> - The second number.</p>  </dd> 
<dt><b>size_t utils_min3(size_t n1, size_t n2, size_t n3)</b></dt> 
<dd>Returns the smallest of the three inputs. <p><b>size_t n1</b> - The first number.</p> <p><b>size_t n2</b> - The second number.</p> <p><b>size_t n3</b> - The third number.</p>  </dd> 
<dt><b>size_t utils_distance(const char* haystack, const char* needle)</b></dt> 
<dd>Computes the Levenshtein distance between the two inputs. <p><b>const char* haystack</b> - The string to search in.</p> <p><b>const char* needle</b> - The string to search for.</p> </dd>
</dl>
