---

title: "bson_json_data_reader_ingest(3)"
name: "bson_json_data_reader_ingest"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_json_data_reader_ingest/"
description: "bson_json_data_reader_ingest – Feed data to a memory based json reader."
---

<pre><code>void
bson_json_data_reader_ingest (bson_json_reader_t *reader,
                              const uint8_t *data,
                              size_t len);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>reader</b>: A bson_json_reader_t.</li> <li><b>data</b>: A uint8_t containing data to feed.</li> <li><b>len</b>: A size_t containing the length of <b>data</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Feed data to a memory based json reader.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
