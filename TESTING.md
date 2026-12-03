<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Nexxus Drako Multimedia -->

# Testing the LMASTER Mod

What still needs a person playing the game in PCSX2, edition by
edition. The tools prove each patch writes the right bytes, but not that
the game does what we think with them. Anyone with the game and PCSX2
can help, and no code is needed.

This list is for **LMASTER Mod 0.7.0**, built from LMAST-Reverse commit
[`a7c0d78`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/a7c0d78f05732489afabadb595e25e0545e401d3).
Its checks come from that commit's own
[`TESTING.md`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/a7c0d78f05732489afabadb595e25e0545e401d3/TESTING.md)
and [`TODO.md`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/a7c0d78f05732489afabadb595e25e0545e401d3/TODO.md),
and the status column of its
[`LMASTER_MOD.md`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/a7c0d78f05732489afabadb595e25e0545e401d3/DOC/LMASTER_MOD.md#status).
The mod's code and its full test history live there; this file picks out
what the three editions players download still need.

## How to take part

1. **Pick a check** below, in the edition you play. Each check says how
   long it takes:
   - *Short*: one match or a few screens.
   - *Season*: part of a season or more.
   - *Career*: several seasons.

   The checks marked **New in 0.7.0** matter most: nobody has played
   them yet.
2. **Patch your disc** as the [README](README.md) shows. Use a separate
   memory card for testing, so a test can't touch a career you care
   about. Saves aren't guaranteed to work from one version to the next:
   back up any save you care about before loading it, and until 1.0.0
   don't get too attached to an LMASTER career.
3. **Play it** and note what you see. A screenshot (F8 in PCSX2) helps.
   For anything about numbers or computer clubs, a save state is best:
   the exact values can be read from it. Take it during a match against
   the computer club you're checking, and say which club and season it
   was.
4. **Report it**: open an
   [issue](https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/issues)
   or post on the [LMAST/SFCC English Fan
   Discord](https://discord.gg/7DNrGye9TZ). "It didn't work" is a result
   too: say what showed instead. You can copy this into your report:

   ```text
   Check:      (the check's name from TESTING.md)
   Edition:    Lite / Full / Max
   Version:    0.7.0
   Date:       YYYY-MM-DD
   Language:   English / French / German / Italian / Spanish
   What I did:
   What I saw:
   Screenshots or save state:
   ```

A confirmed check goes into LMAST-Reverse's docs as "Tested in PCSX2",
with who saw it and the date, and comes off this list at the next
release; the CHANGELOG then drops its *(needs extra testing)* mark. If
you'd like your name in [CONTRIBUTORS.md](CONTRIBUTORS.md), tell us the
name to use.

## All three editions (Lite, Full and Max)

### New in 0.7.0

- [ ] *Short.* **Computer clubs no longer tire all season.** Load a
      career save from spring (March to June), or play one to spring.
      Open a few computer clubs' players' details (from the Information
      screens or a match preview). On the original disc many show
      "fatigued", or "Seriously fatigued". Now none should show
      "Seriously fatigued". Also say whether those clubs feel stronger in
      spring matches than they used to. (In Max, see the stronger check
      under "Max only".)
- [ ] *Short.* **The coach's training plan.** Hire or keep a coach whose
      training policy is man-marking, open the Training screen and let
      the coach make the plan: it should show covering, pressing, speed
      and stamina. With a condition-policy coach, it should show stamina
      and conditioning. Say which coach and policy you had.
- [ ] *Season.* **Computer managers' match policy.** When a computer
      club is behind or ahead late in a match, watch its tactic changes
      and substitutions. A manager who "acts boldly" should change more
      and take more players off than one who "rarely changes". Hard to
      judge by eye: say what you noticed, and which club it was.
- [ ] *Short.* **A much stronger club.** Play a match with a much weaker
      club against a far stronger one (for example a second-division
      side against a top club in a cup). The stronger club should still
      play sensibly: say how it played.
- [ ] *Short.* **The crest editor's three fixed samples.** In the club
      editor's crest screen, pick samples 21, 23 and 24 (counting the
      first as 1) and step through the second layer's choices. Each
      should show a whole picture, with no blank or missing choices.
- [ ] *Short.* **The "two months" and "nine months" injury lines**, now
      in Lite too. When one of your players has a long injury, his
      condition line should read "two months" or "nine months" where it
      fits. Check in each language you play in.

### From earlier versions

- [ ] *Career.* **The travelling salesman's special training coach.** In
      a career from season 8, when the coach visits: hire him, and check
      that his "worked wonders" follow-up comes, then the "has waned"
      message 8 turns after it. Your players' attack patterns should be
      boosted in between. The Lead-Spike Boots (kick strength, tackle,
      contact strength) and the Football Theory Headphones (mental
      abilities) the same way.
- [ ] *Short.* **Pressing at every level**, by eye: a club of
      high-press players closes down harder than on the original disc.
      The patch is confirmed in memory; whether it plays differently is
      a judgement call.
- [ ] *Season.* **PR events and the economy.** A PR event booked in a
      boom should succeed more often than in an average economy; in the
      original, a boom gave no bonus and an average economy took 10% off.
- [ ] *Short.* **The widescreen patch** in each edition, with 0.7.0's
      new file names: the picture is widened in a match, and menus and
      the HUD keep their shape.
- [ ] *Short.* **The title banner.** The title screen shows "LMASTER
      MOD" over the version and the edition's name in a navy and gold box
      at the top left, with the logo untouched and the menu below as
      before. Seen on a Lite disc in English; look in Full and Max, and
      switch the language to French, German, Spanish or Italian once.
- [ ] *Career.* **The moving advert board at the last ground.** In a
      career with the moving board bought and a level-4 stadium, the
      rotating electric boards show at home games, and buying the LCD
      board replaces them; a computer club's level-4 ground shows the
      plain boards, not LCD. The board shop may also refuse the moving
      board at level 4: say what it does.
- [ ] *Short.* **The youth academy's second comment.** A youth
      candidate's page reads "almost no charisma" up to "superb
      charisma" under the summary, with no cut-off or stray spaces. Say
      which screen it was, and try another language if you can.

These can't easily be seen in the game, so a report is welcome if one
happens to show:

- **Long injuries** (the 18-month type) never start as short as a light
  knock.
- **Injuries to players aged 35 and over at full tiredness** look like
  other heavy injuries.
- **Overseas popularity** no longer jumps tenfold in one region (it
  depends on a hidden player rank).
- **A European Club Cup exit in the last 16** earns popularity (the
  points are hidden).

## Full and Max

### New in 0.7.0

- [ ] *Short.* **The player editor with VPF Import on.** Set VPF Import
      to On in the game settings. With no edited player in your club, at
      a year start (week 1, July; you must be in the top division or past
      your first two seasons) the game should offer to make a player.
      Try it with and without a Virtua Pro Football save on the memory
      card: "Yes" to the editor's first question should load a VPF
      player, and "No" should build one from scratch. Play from a
      memory-card save, not a save state: a state taken in or near the
      editor glitches the player. (With VPF Import off it is tested.)
- [ ] *Short.* **The player editor's English.** While in the editor, say
      if any label reads "dummy", or runs past its box (look at
      "Commentary", and the sleeves' "Auto", "Short" and "Long"). In French,
      German, Italian and Spanish many labels still read "dummy": that
      is known.
- [ ] *Short.* **The commentator says your player's name.** Pick a
      spoken name in the editor, play a match and listen. 252 of the
      2,077 names were checked by ear; if the commentator says a name
      differently from how the list spells it, tell us both.
- [ ] *Short.* **Legends.** Build a player named after a legend in the
      list (for example "franz beckenbauer" as a defender for Germany)
      and say whether he gets the legend's abilities.
- [ ] *Season.* **The third tier in the Information menu.** Under
      Competitions, each nation's third tier is the fifth entry. Over a
      whole season, check: the tier's Match description (its structure
      and rules, the winner going up to the second division by name, and
      its last club going down); its League Table, Top Goal Scorers and
      Ratings, with games played; England's, Italy's or the
      Netherlands' play-off entry, which should show the play-off's
      pages; and at the season's end, the All Clubs Ranking and club
      ranks as before.
- [ ] *Career.* **Sponsors follow the world ranking.** Play past the end
      of your first season. Find a computer club that moved far up or
      down the world ranking (Information, All Clubs Ranking). Its main
      sponsor should now suit its new place: a club near the top carries
      a big name. A save state in a match against it lets us read the
      exact sponsor.
- [ ] *Short.* **Oliver Kahn.** Start a new career, and open Bayern's
      squad (club info) and Germany's squad. The keeper should read
      "Oliver Kahn" in full, where the original game shows "Cahwan". Say
      which screens you looked at.

### From earlier versions

- [ ] *Season.* **The third tier's lower cups.** The German Club Cup's
      seeded bracket, one first-round tie in the first week of December
      and the other 7 clubs from the second round, played to its final;
      another nation's lower cup the same way; and the round names on
      the end of tournament screen.
- [ ] *Season.* **Relegation follows this season's table.** At a
      season's end, the warning before it and the drop both follow the
      final table, not last season's.
- [ ] *Season.* **A harsher end.** Finishing last in the second
      division ends the game after that one season.
- [ ] *Short.* **The third tier's text in French, German, Italian or
      Spanish** (the English is tested): the advisor's introduction, the
      Game Over help, the 2nd German League's rules screen and its
      season-start news.
- [ ] *Short.* **The real names in French, German, Italian or Spanish.**
      The news and rules texts that name a competition are hand-edited
      in those languages and haven't been seen in the game.
- [ ] *Short.* **Full's own save folders.** A Full career saves to
      `BESLES-54151-F000` and its VS data to `-V000` (Max's `-M` folder
      is tested).
- [ ] *Career.* **The Special stadium late in a career**: it holds
      100,000, and fills when sold out.
- [ ] *Short.* **The modern font.** Look through the screens for text
      that is cut off, overlaps or sits badly: mainly the longest club,
      player and stadium names in the lists and tables, the news pages,
      the match screens (scoreboard, substitutions, results), the
      text-heavy messages, and the pad buttons and euro sign, and for
      stray specks beside letters. Seen working on the pre-match and
      Select Hometown screens.
- [ ] *Season.* **Computer clubs' sponsors and kit makers.** Every club
      shows a main sponsor and a supplier logo on its kit, each logo
      real and none blank, broken or oversized, two clubs differing, and
      the sponsors changing after a season. Seen on Real Betis, the
      English, Australian and New Zealand clubs and England's national
      team. Still to check: the other leagues, and the Italian, Spanish
      and Dutch clubs (Milan, Barcelona, Ajax and some smaller ones),
      whose kits are generated in the club's colours: say which look
      wrong (colours or pattern) and what they should be. Your own
      club's and the rival's sponsors stay the game's own (the Sponsor
      screen, and the rival's kit in a match).
- [ ] *Career.* **Club eras: managers.** Play a season and into the next
      two. A computer club changes manager every three seasons, a third
      of the clubs each year (the first changes come in 2007-08, 2008-09
      and 2009-10), and the new manager's formations and tactics show in
      the club's play. Your club, the rival and the national teams keep
      their own. A manager is shown nowhere in the game, so the best
      evidence is a save state taken in a match against a computer club:
      say the club and the season. A whole season also has to play with
      no freeze, and save and load once.
- [ ] *Career.* **Club eras: kits.** When a club changes era it wears a
      new kit maker's design with new away colours, the shirt and shorts
      numbers and the emblems show against the colours they sit on, and
      the supplier logo on the shirt belongs to the kit maker whose
      design it is. Check a club that hasn't changed yet as the control,
      and a club after its second or third change. Say which kits look
      wrong.
- [ ] *Short.* **Keeper kits and the club-creation presets.** One of the
      114 clubs with generated kits (Milan, Barcelona, Ajax and others)
      shows proper home and away keeper kits in a match, and creating a
      club starts from kits that show the shirt number and an emblem.
- [ ] *Career.* **The third tier's clubs in the eras.** A third-tier club
      (the playoff clubs of the hidden tier) changes manager and kit
      like the rest, after its second change too.
- [ ] *Short.* **LMAST Realism's club facilities screens, advertising
      boards and league logos on the disc.** They show the pack's
      pictures, with nothing garbled or missing: the facilities screens,
      an advertising board in a match, and the logos on the six-nation
      league screens.
- [ ] *Season.* **Fairer fixtures further on.** On the Schedule screen,
      an English second-division club's home and away games alternate
      through a whole season (the first 16 games are seen), and so do
      another rebuilt league's (a 22-club league, or VS).

## Max only

### New in 0.7.0

- [ ] *Short.* **Computer clubs stay fresh all season.** As the spring
      check under "All three editions", but in Max no computer player
      should show any fatigue line at all. Say whether those clubs feel
      stronger in spring matches.

### From earlier versions

- [ ] *Season.* **Long injuries twice as common**, mostly for tired
      players: over a season, rotate one squad and run another into the
      ground, and compare.
- [ ] *Short.* **Overseas bases** cost twice as much to set up, invest
      in and keep up.
- [ ] *Short.* **Transfer fees by player rank.** On the Post Player
      screen the estimate for a player of the lowest ranks (0 to 5) is
      the original game's, and for ranks 6 to 11 about 1.5 times it: an
      18-year-old of rank 10 that showed £12.3M in 0.5.1 should show
      about £6.2M, in the same career and week. Fees above £120M, up to
      about £246M for the very best player at a top club, also need a
      look, and whether the transfer screens show them correctly.
- [ ] *Season.* **The fanbase's crowds and TV offers**: a big fanbase
      brings bigger crowds and TV offers than a small one, and sells
      more merchandise at the top of the scale (lower merchandise income
      for a small fanbase is tested).
- [ ] *Short.* **Training camps twice as dear, and tours three times**:
      a tour to a region where your club is little known about breaks
      even.
- [ ] *Season.* **Reputation after a season.** Your club's reputation
      grows half as fast from a league finish and at the year's end (a
      win's half is tested). The reputation is hidden, so a save state
      from before and after the season's end is the evidence.

## Match bugs from the original game

Any edition, or the original disc, will do: these bugs are in the
original game, and we are looking for their cause. When one happens,
pause and save a state to its own slot straight away, then note the
slot, the match and what was happening.

- **The stuck ball** (the most useful, since it lasts): a player stands
  still with the ball at his feet, or the ball sits dead in open play,
  sometimes for a whole half in quick play. Save the state while it is
  still stuck.
- **The wrong receiver**: on a switch of play from wing to wing, the
  player chosen to receive the ball is from the wrong side of the pitch.
- **The backwards sprint**: a player with the ball in the attacking
  third turns and sprints back towards his own goal.
- **The throw-in out of play**: a throw-in goes to the player just in
  front, who dribbles it straight out of play.
