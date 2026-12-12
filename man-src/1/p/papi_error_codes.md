---

title: "papi_error_codes(1)"
name: "papi_error_codes"
section: "1"
letter: "p"
url: "/docs/linux/man/1-papi_error_codes/"
description: "papi_error_codes - papi_error_codes utility. file error_codes.c"
---

papi_error_codes - papi_error_codes utility. 

 file error_codes.c 

<h2 class="name">NAME</h2>
 

 

 papi_error_codes - lists all currently defined PAPI error codes. 

<h2>Synopsis</h2>

 

 papi_error_codes

<h2>Description</h2>

 

 papi_error_codes is a PAPI utility program that displays all defined error codes from papi.h and their error strings from papi_data.h. If an error string is not defined, a warning is generated. This can help trap newly defined error codes for which error strings are not yet defined.

<h2>Options</h2>

 

 This utility has no command line options.

<h2>Bugs</h2>

 

 There are no known bugs in this utility. If you find a bug, it should be reported to the PAPI Mailing List at ptools-perfapi [at] ptools.org.
