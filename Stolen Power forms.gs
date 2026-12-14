/**
 * Stolen Power: creates two Google Forms in your Drive.
 *   1. Share your story
 *   2. Tell us about a bill we're missing
 *
 * How to run (about two minutes):
 *   1. Go to https://script.google.com and click "New project".
 *   2. Delete what is in the editor, paste this whole file, click the save icon.
 *   3. Choose "createStolenPowerForms" in the function menu and click Run.
 *   4. Approve the permission prompt (it asks to create forms in your Drive).
 *   5. Open "Execution log". It lists the edit link and the public link for each form.
 *
 * Both forms and their response sheets belong to whoever runs this.
 * To hand them to Advancement Project later, add them as collaborators or transfer ownership in Drive.
 */
function createStolenPowerForms() {
  var story = buildStoryForm_();
  var bill = buildBillForm_();
  Logger.log('SHARE YOUR STORY');
  Logger.log('  Edit:   ' + story.getEditUrl());
  Logger.log('  Public: ' + story.getPublishedUrl());
  Logger.log('TELL US ABOUT A BILL');
  Logger.log('  Edit:   ' + bill.getEditUrl());
  Logger.log('  Public: ' + bill.getPublishedUrl());
}

function buildStoryForm_() {
  var f = FormApp.create('Share your story: Stolen Power');
  f.setDescription(
    'Has your state taken a decision away from your community? Your schools, your water, your police, ' +
    'your wages, your housing, your vote.\n\n' +
    'Advancement Project is gathering stories from people who have lived it. We read every one. ' +
    'With your permission, some will appear on the Stolen Power site so that people in other places ' +
    'can see what this looks like and what neighbors are doing about it.\n\n' +
    'This takes about ten minutes. Nothing is published without your consent.'
  );
  f.setCollectEmail(false);
  f.setConfirmationMessage('Thank you. Someone from the team will be in touch before anything you shared is published.');

  f.addSectionHeaderItem().setTitle('About you');
  f.addTextItem().setTitle('Full name').setHelpText('Optional.');
  f.addTextItem().setTitle('Preferred name').setHelpText('What should we call you?').setRequired(true);
  f.addMultipleChoiceItem().setTitle('Would you like this story to be shared anonymously?')
    .setChoiceValues(['Yes', 'No']).setRequired(true);
  f.addTextItem().setTitle('Contact information').setHelpText('Phone or email. We use it only to follow up with you.').setRequired(true);
  f.addTextItem().setTitle('Where do you live?').setHelpText('City, State').setRequired(true);

  f.addSectionHeaderItem().setTitle('What happened');
  f.addCheckboxItem().setTitle('What did the state take over, block or overrule?')
    .setChoiceValues([
      'Our schools',
      'Our water or other public services',
      'Our police or public safety',
      'Housing and rent',
      'Wages and workers\' rights',
      'Voting and elections',
      'Immigration policy',
      'Health or the environment',
      'The right to protest'
    ]).showOtherOption(true).setRequired(true);
  f.addTextItem().setTitle('When did it happen?').setHelpText('A year is enough, for example 2023. If it is still happening, say so.').setRequired(true);
  f.addParagraphTextItem().setTitle('What happened?')
    .setHelpText('What did your community decide, need or vote for? What did the state do?').setRequired(true);
  f.addParagraphTextItem().setTitle('What has it meant for you, your family or your neighbors?').setRequired(true);
  f.addParagraphTextItem().setTitle('What are you and your neighbors doing about it?').setHelpText('Optional.');
  f.addParagraphTextItem().setTitle('If you could decide this yourselves, what would you do?').setHelpText('Optional.');

  f.addSectionHeaderItem().setTitle('Photos, video and follow-up');
  f.addMultipleChoiceItem().setTitle('Do you have a photo or video you would like to share?')
    .setHelpText('If yes, we will contact you with a way to send it.')
    .setChoiceValues(['Yes', 'No']).setRequired(true);
  f.addMultipleChoiceItem().setTitle('May we contact you for a longer conversation or a filmed interview?')
    .setChoiceValues(['Yes', 'No', 'Maybe, ask me first']).setRequired(true);
  f.addCheckboxItem().setTitle('Would you like to hear about campaigns near you?')
    .setChoiceValues(['Yes, send me updates']);

  f.addSectionHeaderItem().setTitle('Terms of use')
    .setHelpText(
      'By submitting this form, you consent to Advancement Project and its partner Zealous posting, organizing, ' +
      'summarizing and analyzing what you share so that other advocates and the public can learn from it. ' +
      'This permission is nonexclusive: your story stays yours and you may share it anywhere else. ' +
      'We will not publish your name or contact information unless you give permission in this form. ' +
      'To change or withdraw what you submitted, contact Advancement Project.'
    );
  f.addCheckboxItem().setTitle('Do you agree with the terms of use?').setChoiceValues(['Yes']).setRequired(true);
  return f;
}

function buildBillForm_() {
  var f = FormApp.create('Tell us about a bill we\'re missing: Stolen Power tracker');
  f.setDescription(
    'The tracker follows bills that take power away from cities, counties and school districts. ' +
    'If you know of one we have not listed, tell us here. A bill number and a state are enough to get us started.\n\n' +
    'We check every submission before it is added.'
  );
  f.setCollectEmail(false);
  f.setConfirmationMessage('Thank you. We will check the bill and add it to the tracker if it fits.');

  f.addSectionHeaderItem().setTitle('The bill');
  f.addListItem().setTitle('State').setChoiceValues(STATES_()).setRequired(true);
  f.addTextItem().setTitle('Bill number').setHelpText('For example HB 495 or SB 1444.').setRequired(true);
  f.addTextItem().setTitle('Year or session').setHelpText('For example 2026.');
  f.addTextItem().setTitle('Link to the bill').setHelpText('The legislature\'s page, a news story, anything that helps us find it.');
  f.addParagraphTextItem().setTitle('What would it take away from local communities?').setRequired(true);
  f.addCheckboxItem().setTitle('What is it about?')
    .setChoiceValues([
      'State takeover of police',
      'State takeover of schools',
      'Police funding',
      'Elections and voting',
      'Immigration',
      'Housing',
      'Protest',
      'Health',
      'Environment',
      'Home rule powers',
      'Blanket preemption (many issues at once)',
      'Racist history, monuments or curriculum'
    ]).showOtherOption(true);
  f.addListItem().setTitle('Where does it stand?')
    .setChoiceValues(['Introduced', 'In committee', 'Passed one chamber', 'Passed both chambers', 'Signed into law', 'Vetoed or died', 'Not sure']);
  f.addTextItem().setTitle('Does it target a specific city, county or school district?').setHelpText('Optional. Name it if so.');

  f.addSectionHeaderItem().setTitle('About you (optional)');
  f.addTextItem().setTitle('Your name');
  f.addTextItem().setTitle('Organization');
  f.addTextItem().setTitle('Email').setHelpText('Only if you are open to a follow-up question.');
  return f;
}

function STATES_() {
  return ['U.S. Congress', 'Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 'Colorado', 'Connecticut', 'Delaware',
    'District of Columbia', 'Florida', 'Georgia', 'Hawaii', 'Idaho', 'Illinois', 'Indiana', 'Iowa', 'Kansas', 'Kentucky',
    'Louisiana', 'Maine', 'Maryland', 'Massachusetts', 'Michigan', 'Minnesota', 'Mississippi', 'Missouri', 'Montana',
    'Nebraska', 'Nevada', 'New Hampshire', 'New Jersey', 'New Mexico', 'New York', 'North Carolina', 'North Dakota',
    'Ohio', 'Oklahoma', 'Oregon', 'Pennsylvania', 'Rhode Island', 'South Carolina', 'South Dakota', 'Tennessee', 'Texas',
    'Utah', 'Vermont', 'Virginia', 'Washington', 'West Virginia', 'Wisconsin', 'Wyoming'];
}
