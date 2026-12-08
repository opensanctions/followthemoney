import { Model, defaultModel } from '../src'

describe('ftm/PropertyType class', () => {
  const model = new Model(defaultModel);

  it('has description property', () => {
    const name = model.types['name'];
    expect(name.description).toContain('A name used for a person or company.');
  });

  it('has risk topics', () => {
    const topic = model.types['topic'];
    expect(topic.isRisk('sanction')).toBe(true);
    expect(topic.isRisk('asset.frozen')).toBe(false);
    expect(model.types['name'].risks.size).toBe(0);
  });
});
