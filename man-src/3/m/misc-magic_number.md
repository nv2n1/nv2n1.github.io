---
title: "Misc.Magic_number(3)"
name: "misc-magic_number"
section: "3"
letter: "m"
url: "/docs/linux/man/3-misc-magic_number/"
description: "Misc.Magic_number – no description"
---

<p>Misc.Magic_number – no description</p> <h2>Module</h2>
<p>Module Misc.Magic_number</p> <h2>Documentation</h2>
<p>Module <b>Magic_number</b> <br/> : <b>sig end</b></p>

<p>a typical magic number is &quot;Caml1999I011&quot;; it is formed of an alphanumeric prefix, here Caml1990I, followed by a version, here 011. The prefix identifies the kind of the versioned data: here the I indicates that it is the magic number for .cmi files.</p>
<p>All magic numbers have the same byte length, <b>magic_length</b> , and this is important for users as it gives them the number of bytes to read to obtain the byte sequence that should be a magic number. Typical user code will look like:</p>
<pre>        let ic = open_in_bin path in
        let magic =
          try really_input_string ic Magic_number.magic_length
          with End_of_file -&gt; ... in
        match Magic_number.parse magic with
        | Error parse_error -&gt; ...
        | Ok info -&gt; ...
      
</pre>
<p>A given compiler version expects one specific version for each kind of object file, and will fail if given an unsupported version. Because versions grow monotonically, you can compare the parsed version with the expected &quot;current version&quot; for a kind, to tell whether the wrong-magic object file comes from the past or from the future.</p>
<p>An example of code block that expects the &quot;currently supported version&quot; of a given kind of magic numbers, here <b>Cmxa</b> , is as follows:</p>
<pre>        let ic = open_in_bin path in
        begin
          try Magic_number.(expect_current Cmxa (get_info ic)) with
          | Parse_error error -&gt; ...
          | Unexpected error -&gt; ...
        end;
        ...
      
</pre>
<p>Parse errors distinguish inputs that are <b>Not_a_magic_number str</b> , which are likely to come from the file being completely different, and <b>Truncated str</b> , raised by headers that are the (possibly empty) prefix of a valid magic number.</p>
<p>Unexpected errors correspond to valid magic numbers that are not the one expected, either because it corresponds to a different kind, or to a newer or older version.</p>
<p>The helper functions <b>explain_parse_error</b> and <b>explain_unexpected_error</b> will generate a textual explanation of each error, for use in error messages.</p>
<p><i>type native_obj_config</i> = { <br/> flambda : <b>bool</b> ; <br/> }</p>

<p>native object files have a format and magic number that depend on certain native-compiler configuration parameters. This configuration space is expressed by the <b>native_obj_config</b> type.</p>

<p><i>val native_obj_config</i> : <b>native_obj_config</b></p>
<p>the native object file configuration of the active/configured compiler.</p>

<p><i>type version</i> = <b>int</b></p>

<p><i>type kind</i> = <br/> | Exec <br/> | Cmi <br/> | Cmo <br/> | Cma <br/> | Cmx <b>of</b> <b>native_obj_config</b> <br/> | Cmxa <b>of</b> <b>native_obj_config</b> <br/> | Cmxs <br/> | Cmt <br/> | Ast_impl <br/> | Ast_intf</p>

<p><i>type info</i> = { <br/> kind : <b>kind</b> ; <br/> version : <b>version</b> ; (* Note: some versions of the compiler use the same <b>version</b> suffix for all kinds, but others use different versions counters for different kinds. We may only assume that versions are growing monotonically (not necessarily always by one) between compiler versions. <br/> *) <br/> }</p>

<p><i>type raw</i> = <b>string</b></p>

<p>the type of raw magic numbers, such as &quot;Caml1999A027&quot; for the .cma files of OCaml 4.10</p>

 <h3>Parsing magic numbers</h3>
<p><i>type parse_error</i> = <br/> | Truncated <b>of</b> <b>string</b> <br/> | Not_a_magic_number <b>of</b> <b>string</b></p>

<p><i>val explain_parse_error</i> : <b>kind option -&gt; parse_error -&gt; string</b></p>
<p>Produces an explanation for a parse error. If no kind is provided, we use an unspecific formulation suggesting that any compiler-produced object file would have been satisfying.</p>

<p><i>val parse</i> : <b>raw -&gt;</b> <b>(info, parse_error) result</b></p>
<p>Parses a raw magic number</p>

<p><i>val read_info</i> : <b>in_channel -&gt;</b> <b>(info, parse_error) result</b></p>
<p>Read a raw magic number from an input channel.</p>
<p>If the data read <b>str</b> is not a valid magic number, it can be recovered from the <b>Truncated str | Not_a_magic_number str</b> payload of the <b>Error parse_error</b> case.</p>
<p>If parsing succeeds with an <b>Ok info</b> result, we know that exactly <b>magic_length</b> bytes have been consumed from the input_channel.</p>
<p>If you also wish to enforce that the magic number is at the current version, see <b>Misc.Magic_number.read_current_info</b> below.</p>

<p><i>val magic_length</i> : <b>int</b></p>
<p>all magic numbers take the same number of bytes</p>

 <h3>Checking that magic numbers are current</h3>
<p><i>type</i> <b>'a</b> <i>unexpected</i> = { <br/> expected : <b>'a</b> ; <br/> actual : <b>'a</b> ; <br/> }</p>

<p><i>type unexpected_error</i> = <br/> | Kind <b>of</b> <b>kind unexpected</b> <br/> | Version <b>of</b> <b>kind</b> <b>* version unexpected</b></p>

<p><i>val check_current</i> : <b>kind -&gt;</b> <b>info -&gt;</b> <b>(unit, unexpected_error) result</b></p>

<p><b>check_current kind info</b> checks that the provided magic <b>info</b> is the current version of <b>kind</b> 's magic header.</p>

<p><i>val explain_unexpected_error</i> : <b>unexpected_error -&gt; string</b></p>
<p>Provides an explanation of the <b>unexpected_error</b> .</p>

<p><i>type error</i> = <br/> | Parse_error <b>of</b> <b>parse_error</b> <br/> | Unexpected_error <b>of</b> <b>unexpected_error</b></p>

<p><i>val read_current_info</i> : <b>expected_kind:kind option -&gt;</b> <b>in_channel -&gt;</b> <b>(info, error) result</b></p>
<p>Read a magic number as <b>read_info</b> , and check that it is the current version as its kind. If the <b>expected_kind</b> argument is <b>None</b> , any kind is accepted.</p>

 <h3>Information on magic numbers</h3>
<p><i>val string_of_kind</i> : <b>kind -&gt; string</b></p>
<p>a user-printable string for a kind, eg. &quot;exec&quot; or &quot;cmo&quot;, to use in error messages.</p>

<p><i>val human_name_of_kind</i> : <b>kind -&gt; string</b></p>
<p>a user-meaningful name for a kind, eg. &quot;executable file&quot; or &quot;bytecode object file&quot;, to use in error messages.</p>

<p><i>val current_raw</i> : <b>kind -&gt; raw</b></p>
<p>the current magic number of each kind</p>

<p><i>val current_version</i> : <b>kind -&gt; version</b></p>
<p>the current version of each kind</p>

 <h3>Raw representations</h3>
<p>Mainly for internal usage and testing.</p>
<p><i>type raw_kind</i> = <b>string</b></p>

<p>the type of raw magic numbers kinds, such as &quot;Caml1999A&quot; for .cma files</p>

<p><i>val parse_kind</i> : <b>raw_kind -&gt; kind option</b></p>
<p>parse a raw kind into a kind</p>

<p><i>val raw_kind</i> : <b>kind -&gt; raw_kind</b></p>
<p>the current raw representation of a kind.</p>
<p>In some cases the raw representation of a kind has changed over compiler versions, so other files of the same kind may have different raw kinds. Note that all currently known cases are parsed correctly by <b>parse_kind</b> .</p>

<p><i>val raw</i> : <b>info -&gt; raw</b></p>
<p>A valid raw representation of the magic number.</p>
<p>Due to past and future changes in the string representation of magic numbers, we cannot guarantee that the raw strings returned for past and future versions actually match the expectations of those compilers. The representation is accurate for current versions, and it is correctly parsed back into the desired version by the parsing functions above.</p>

<p><i>val all_kinds</i> : <b>kind list</b></p>
