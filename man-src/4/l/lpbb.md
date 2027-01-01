---
title: "lpbb(4)"
name: "lpbb"
section: "4"
letter: "l"
url: "/docs/linux/man/4-lpbb/"
description: "lpbb – parallel port I2C bit-banging interface"
---

<p><code>lpbb</code> – parallel port I2C bit-banging interface</p> <h2>SYNOPSIS</h2>
<p>device iicbus device iicbb</p><p>device lpbb device iic</p><h2>DESCRIPTION</h2>
<p>The <i>lpbb</i> driver supports the Philips official I2C parallel bit-banging interface.</p> <pre>                                         LS05 pin 14 (Vcc) o      -------
                                                           |      |     |
            +--+--+---------------------+--+--+------------+------+-o 1 |
            |  |  |                     |  |  |           ===.1uF | +5V |
  -------- [R][R][R] 3x10K       3x10K [R][R][R]   LS05    |      |     |
  |      |  |  |  |                     |  |  |    pin 7 o-+------+-o 2 |
  | 12 o-+--+  |  |   3|\ 4             |  |  |    (Gnd)          | GND |
  | 17 o-+-----|--|----| &gt;o-------------+--|--|--------------+    |     |
  |      |     |  |    |/        8 /|9     |  |     10 /|11  +----+-o 3 |
  | 15 o-+-----+--|--------------o&lt; |------+--|------o&lt; |----+    | SCL |
  |      |        |   1|\ 2        \|         |        \|         |     |
  |  9 o-+--------|----| &gt;o-------------------+--------------+----+-o 4 |
  |      |        |    |/                            6 /|5   |    | SDA |
  | 11 o-+--------+----------------------------------o&lt; |----+    -------
  | 10 o-+-+                                           \|          4-pin
  | 13 o-+-+--oGND                                              Connector
  | 25 o-+-+      ------------------ Part List --------------------------
  --------        | 1 - .1 uF capacitor   | 6 - 10K 5% resistors        |
  25-pin male D   | 1 - 4-pin connector   | 1 - 25-pin male D connector |
  connector to PC | 1 - 74LS05 open collector hex inverter              |
  printer port    -------------------------------------------------------</pre> <h2>SEE ALSO</h2>
<p>iicbb(4), iicbus(4), ppbus(4)</p> <h2>HISTORY</h2>
<p>The <code>lpbb</code> manual page first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Nicolas Souchu.</p>
